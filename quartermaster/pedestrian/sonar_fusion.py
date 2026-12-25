from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from pedestrian_nav import CameraObstacle

SPEED_OF_SOUND_MPS = 343.0  # ~20 C dry air; adjust with ambient temp if needed


@dataclass(frozen=True)
class SonarEcho:
    """Acoustic range reading returned by AudioVideoEngine-CPP."""
    sector: str              # "left" | "ahead" | "right"
    bearing_deg: float
    range_m: float
    snr_db: float            # Signal-to-noise ratio
    timestamp: float
    material_hint: str = "unknown"  # "wall", "glass", "door", "curb", "unknown"

    @classmethod
    def from_round_trip_us(
        cls,
        round_trip_us: float,
        sector: str,
        bearing_deg: float,
        snr_db: float,
        timestamp: float,
        speed_mps: float = SPEED_OF_SOUND_MPS,
    ) -> SonarEcho:
        range_m = max(0.0, (round_trip_us * 1e-6) * speed_mps * 0.5)
        return cls(
            sector=sector,
            bearing_deg=bearing_deg,
            range_m=range_m,
            snr_db=snr_db,
            timestamp=timestamp,
        )


class SonarEngineProvider(Protocol):
    """Bridge to AudioVideoEngine-CPP's acoustic ranging worker."""
    def poll_echoes(self) -> list[SonarEcho]: ...


def fuse_camera_and_sonar(
    camera_obstacles: list[CameraObstacle],
    sonar_echoes: list[SonarEcho],
    min_snr_db: float = 8.0,
    max_alert_m: float = 2.6,
) -> list[CameraObstacle]:
    """Merge camera detections with verified sonar echoes into one sorted alert list."""
    fused: list[CameraObstacle] = list(camera_obstacles)

    for echo in sonar_echoes:
        if echo.snr_db < min_snr_db or echo.range_m <= 0.05 or echo.range_m > max_alert_m:
            continue

        # Avoid duplicating a camera hit already in the same bearing cone and distance band.
        already_seen = any(
            abs(obs.bearing_deg - echo.bearing_deg) <= 18.0
            and abs(obs.distance_m - echo.range_m) <= 0.45
            for obs in fused
        )
        if already_seen:
            continue

        label = "acoustic wall or glass" if echo.material_hint == "unknown" else f"sonar {echo.material_hint}"
        fused.append(
            CameraObstacle(
                label=label,
                distance_m=round(echo.range_m, 2),
                bearing_deg=echo.bearing_deg,
                confidence=min(0.99, max(0.4, (echo.snr_db - min_snr_db) / 25.0 + 0.5)),
                is_drop_off=False,
            )
        )

    fused.sort(key=lambda o: (not o.is_drop_off, o.distance_m))
    return fused
