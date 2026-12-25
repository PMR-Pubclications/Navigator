from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any

from sonar_fusion import SonarEcho


def speed_of_sound_mps(temp_c: float) -> float:
    """Dry-air acoustic velocity adjusted for elevated room/smoke temperatures."""
    clamped_c = max(-20.0, min(600.0, temp_c))
    return 331.3 * math.sqrt(1.0 + (clamped_c / 273.15))


def echo_range_m(round_trip_us: float, temp_c: float = 20.0) -> float:
    c = speed_of_sound_mps(temp_c)
    return max(0.0, (round_trip_us * 1e-6) * c * 0.5)


@dataclass(frozen=True)
class EgressBreadcrumb:
    step_id: int
    heading_deg: float
    distance_m: float
    timestamp: float
    label: str = "breadcrumb"


@dataclass
class SmokeRoomSonarFilter:
    """Filters AudioVideoEngine-CPP echoes for high-noise, smoky interior search and egress."""

    min_snr_db: float = 12.0          # Higher floor to reject SCBA hiss & alarm bleed
    max_room_range_m: float = 6.5
    close_hazard_m: float = 1.1
    breadcrumbs: list[EgressBreadcrumb] = field(default_factory=list)

    def record_advance(self, heading_deg: float, distance_m: float, timestamp: float, label: str = "advance") -> None:
        idx = len(self.breadcrumbs) + 1
        self.breadcrumbs.append(
            EgressBreadcrumb(step_id=idx, heading_deg=heading_deg, distance_m=distance_m, timestamp=timestamp, label=label)
        )

    def reciprocal_egress_bearing_deg(self) -> float | None:
        """Return the 180-degree back-bearing from the last recorded breadcrumb."""
        if not self.breadcrumbs:
            return None
        last = self.breadcrumbs[-1]
        return (last.heading_deg + 180.0) % 360.0

    def assess_room(self, echoes: list[SonarEcho], temp_c: float = 20.0) -> dict[str, Any]:
        c = speed_of_sound_mps(temp_c)
        valid = [
            e for e in echoes
            if e.snr_db >= self.min_snr_db and 0.15 <= e.range_m <= self.max_room_range_m
        ]

        # Collapse multipath reflections per sector to the closest credible surface.
        nearest_by_sector: dict[str, SonarEcho] = {}
        for echo in valid:
            sec = echo.sector if echo.sector in ("left", "ahead", "right") else "ahead"
            prev = nearest_by_sector.get(sec)
            if prev is None or echo.range_m < prev.range_m:
                nearest_by_sector[sec] = echo

        hazards: list[str] = []
        for sec in ("ahead", "left", "right"):
            echo = nearest_by_sector.get(sec)
            if echo and echo.range_m <= self.close_hazard_m:
                hazards.append(f"{sec} {echo.material_hint} at {echo.range_m:.1f} meters")

        egress_deg = self.reciprocal_egress_bearing_deg()
        if hazards:
            spoken = f"Close boundary: {', '.join(hazards)}."
        elif nearest_by_sector:
            ahead = nearest_by_sector.get("ahead")
            spoken = (
                f"Room open ahead {ahead.range_m:.1f} meters."
                if ahead else "Side boundaries mapped; path center clear."
            )
        else:
            spoken = "No reliable sonar return; stay low and sweep."

        if egress_deg is not None:
            spoken += f" Egress bearing {int(round(egress_deg))} degrees."

        return {
            "ok": True,
            "temp_c": temp_c,
            "speed_of_sound_mps": round(c, 1),
            "sectors": {k: v.__dict__ for k, v in nearest_by_sector.items()},
            "close_hazards": hazards,
            "egress_bearing_deg": egress_deg,
            "spoken_summary": spoken,
        }
