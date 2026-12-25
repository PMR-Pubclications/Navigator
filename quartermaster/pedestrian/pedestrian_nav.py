from __future__ import annotations

import json
import math
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Protocol


@dataclass(frozen=True)
class ImuSample:
    """Accelerometer (m/s^2) and gyroscope (rad/s) reading."""
    ax: float
    ay: float
    az: float
    gx: float
    gy: float
    gz: float
    timestamp: float

    @property
    def accel_mag(self) -> float:
        return math.sqrt(self.ax * self.ax + self.ay * self.ay + self.az * self.az)

    @property
    def gyro_mag(self) -> float:
        return math.sqrt(self.gx * self.gx + self.gy * self.gy + self.gz * self.gz)


@dataclass(frozen=True)
class CameraObstacle:
    label: str
    distance_m: float
    bearing_deg: float       # Negative = left, 0 = ahead, positive = right
    confidence: float        # 0.0 .. 1.0
    is_drop_off: bool = False


@dataclass(frozen=True)
class FloorNode:
    node_id: str
    label: str
    x_m: float
    y_m: float
    floor: int = 0
    neighbors: tuple[str, ...] = ()


@dataclass
class FallDetector:
    """Detects free-fall -> impact -> post-fall stillness and opens a 911 check."""
    freefall_threshold_mps2: float = 3.5
    impact_threshold_mps2: float = 24.0
    rotation_threshold_rps: float = 3.2
    confirm_window_s: float = 15.0
    _saw_freefall_at: float | None = field(default=None, init=False)
    _pending_prompt_until: float = field(default=0.0, init=False)

    def ingest(self, sample: ImuSample) -> dict[str, Any]:
        mag = sample.accel_mag
        rot = sample.gyro_mag

        if mag < self.freefall_threshold_mps2:
            self._saw_freefall_at = sample.timestamp

        impacted = mag >= self.impact_threshold_mps2 and rot >= self.rotation_threshold_rps
        recent_fall = (
            self._saw_freefall_at is not None
            and 0.0 <= (sample.timestamp - self._saw_freefall_at) <= 1.5
        )

        if impacted and (recent_fall or rot >= self.rotation_threshold_rps * 1.35):
            self._saw_freefall_at = None
            self._pending_prompt_until = sample.timestamp + self.confirm_window_s
            return {
                "fall_detected": True,
                "ask_911": True,
                "deadline_ts": self._pending_prompt_until,
                "spoken_summary": (
                    "Fall detected. Do you need 911? "
                    f"Say confirm within {int(self.confirm_window_s)} seconds, or say cancel."
                ),
            }

        return {"fall_detected": False, "ask_911": False}

    def resolve_911_prompt(self, user_response: str, now_ts: float) -> dict[str, Any]:
        norm = user_response.strip().lower()
        if now_ts > self._pending_prompt_until:
            return {"action": "expired", "dial_911": False, "spoken_summary": "911 check expired."}
        self._pending_prompt_until = 0.0
        if any(tok in norm for tok in ("yes", "911", "help", "confirm", "emergency")):
            return {"action": "dispatch_911", "dial_911": True, "spoken_summary": "Confirmed. Triggering 911 request."}
        return {"action": "cancelled", "dial_911": False, "spoken_summary": "911 alert cancelled."}


class CameraDepthProvider(Protocol):
    def detect_ahead(self) -> list[CameraObstacle]: ...


class TransitRouteProvider(Protocol):
    def plan_door_to_door(self, origin: str, destination: str, mode: str = "transit_walk") -> list[dict[str, Any]]: ...


class IndoorFloorPlanGraph:
    """Maps public building walls/nodes for room-level navigation without sight."""

    def __init__(self, building_id: str, wall_segments: list[tuple[float, float, float, float]] | None = None) -> None:
        self.building_id = building_id
        self.wall_segments = wall_segments or []
        self.nodes: dict[str, FloorNode] = {}

    @classmethod
    def from_json(cls, path: Path) -> IndoorFloorPlanGraph:
        data = json.loads(path.read_text(encoding="utf-8"))
        graph = cls(
            building_id=str(data["building_id"]),
            wall_segments=[tuple(seg) for seg in data.get("walls", [])],  # type: ignore[misc]
        )
        for item in data.get("nodes", []):
            node = FloorNode(
                node_id=str(item["id"]),
                label=str(item.get("label", item["id"])),
                x_m=float(item["x"]),
                y_m=float(item["y"]),
                floor=int(item.get("floor", 0)),
                neighbors=tuple(str(n) for n in item.get("neighbors", [])),
            )
            graph.nodes[node.node_id] = node
        return graph

    def shortest_path(self, start_id: str, goal_id: str) -> list[FloorNode]:
        if start_id not in self.nodes or goal_id not in self.nodes:
            return []
        queue: list[tuple[str, list[str]]] = [(start_id, [start_id])]
        visited = {start_id}
        while queue:
            curr, path = queue.pop(0)
            if curr == goal_id:
                return [self.nodes[nid] for nid in path]
            for nxt in self.nodes[curr].neighbors:
                if nxt not in visited and nxt in self.nodes:
                    visited.add(nxt)
                    queue.append((nxt, path + [nxt]))
        return []


class PedestrianNavigator:
    """Combines fall safety, camera obstacle alerts, transit legs, and indoor floor plans."""

    def __init__(
        self,
        camera: CameraDepthProvider,
        transit: TransitRouteProvider,
        on_alert: Callable[[str, str], None],  # (spoken_text, haptic_mode)
        alert_distance_m: float = 2.4,
    ) -> None:
        self.camera = camera
        self.transit = transit
        self.on_alert = on_alert
        self.alert_distance_m = alert_distance_m
        self.fall_detector = FallDetector()
        self.floor_plans: dict[str, IndoorFloorPlanGraph] = {}

    def load_floor_plan(self, path: Path) -> IndoorFloorPlanGraph:
        plan = IndoorFloorPlanGraph.from_json(path)
        self.floor_plans[plan.building_id] = plan
        return plan

    def step_sensors(self, imu: ImuSample) -> dict[str, Any]:
        fall = self.fall_detector.ingest(imu)
        if fall.get("ask_911"):
            self.on_alert(fall["spoken_summary"], "tripwire")
            return fall

        obstacles = [
            obs for obs in self.camera.detect_ahead()
            if obs.is_drop_off or obs.distance_m <= self.alert_distance_m
        ]
        obstacles.sort(key=lambda o: o.distance_m)

        alerts: list[str] = []
        for obs in obstacles[:2]:
            direction = "ahead" if abs(obs.bearing_deg) < 15 else ("left" if obs.bearing_deg < 0 else "right")
            kind = "drop-off or stairs" if obs.is_drop_off else obs.label
            msg = f"{kind} {direction}, {obs.distance_m:.1f} meters."
            alerts.append(msg)
            self.on_alert(msg, "prompt" if obs.is_drop_off else "info")

        return {"fall_detected": False, "alerts": alerts, "spoken_summary": " ".join(alerts)}

    def plan_door_to_office(
        self,
        door_address: str,
        destination_label: str,
        building_id: str | None = None,
        entry_node: str = "entrance",
        office_node: str = "office",
    ) -> dict[str, Any]:
        outdoor_legs = self.transit.plan_door_to_door(door_address, destination_label, mode="transit_walk")
        indoor_steps: list[str] = []
        if building_id and building_id in self.floor_plans:
            path = self.floor_plans[building_id].shortest_path(entry_node, office_node)
            indoor_steps = [f"Floor {n.floor}: {n.label}" for n in path]

        spoken = (
            f"Route from {door_address} to {destination_label}: "
            f"{len(outdoor_legs)} transit or walk legs"
            + (f", then {len(indoor_steps)} indoor waypoints." if indoor_steps else ".")
        )
        self.on_alert(spoken, "confirm")
        return {
            "ok": True,
            "outdoor_legs": outdoor_legs,
            "indoor_waypoints": indoor_steps,
            "spoken_summary": spoken,
        }
