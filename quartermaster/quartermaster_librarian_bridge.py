from __future__ import annotations

import hashlib
import hmac
import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Literal, Protocol

Division = Literal["police", "fire", "ems", "municipal_logistics"]
OperateMode = Literal["drive", "fly", "pilot"]


@dataclass(frozen=True)
class GoNoGoRequest:
    request_id: str
    user_id: str
    vehicle_id: str
    division: Division
    mode: OperateMode
    min_clearance: int
    issued_at: int


@dataclass(frozen=True)
class LibrarianAttestation:
    request_id: str
    user_id: str
    credential_valid: bool
    active_status: str          # e.g. "active", "suspended", "expired", "revoked"
    division: Division
    allowed_modes: tuple[OperateMode, ...]
    clearance_level: int
    assigned_vehicles: tuple[str, ...]
    expires_at: int
    signature_hex: str


@dataclass(frozen=True)
class GoNoGoDecision:
    decision: Literal["GO", "NO-GO"]
    request_id: str
    user_id: str
    vehicle_id: str
    reasons: tuple[str, ...]


class LibrarianClient(Protocol):
    def attest_personnel(self, req: GoNoGoRequest) -> LibrarianAttestation: ...


def canonical_attestation_bytes(att: LibrarianAttestation) -> bytes:
    payload = {
        "request_id": att.request_id,
        "user_id": att.user_id,
        "credential_valid": att.credential_valid,
        "active_status": att.active_status,
        "division": att.division,
        "allowed_modes": list(att.allowed_modes),
        "clearance_level": att.clearance_level,
        "assigned_vehicles": list(att.assigned_vehicles),
        "expires_at": att.expires_at,
    }
    return json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")


def verify_attestation_signature(att: LibrarianAttestation, shared_secret: bytes) -> bool:
    expected = hmac.new(shared_secret, canonical_attestation_bytes(att), hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, att.signature_hex)


class HttpLibrarianClient:
    """Local/internal HTTP bridge to the Librarian service in Trust-Main."""

    def __init__(self, endpoint_url: str, bearer_token_env: str = "TRUST_LIBRARIAN_TOKEN", timeout_s: float = 5.0) -> None:
        self.endpoint_url = endpoint_url
        self.bearer_token_env = bearer_token_env
        self.timeout_s = timeout_s

    def attest_personnel(self, req: GoNoGoRequest) -> LibrarianAttestation:
        token = os.environ.get(self.bearer_token_env, "").strip()
        headers = {"Content-Type": "application/json", "X-Bridge-Caller": "quartermaster"}
        if token:
            headers["Authorization"] = f"Bearer {token}"

        body = json.dumps(req.__dict__, sort_keys=True).encode("utf-8")
        http_req = urllib.request.Request(self.endpoint_url, data=body, method="POST", headers=headers)
        with urllib.request.urlopen(http_req, timeout=self.timeout_s) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        return LibrarianAttestation(
            request_id=data["request_id"],
            user_id=data["user_id"],
            credential_valid=bool(data["credential_valid"]),
            active_status=data["active_status"],
            division=data["division"],
            allowed_modes=tuple(data["allowed_modes"]),
            clearance_level=int(data["clearance_level"]),
            assigned_vehicles=tuple(data.get("assigned_vehicles", [])),
            expires_at=int(data["expires_at"]),
            signature_hex=data["signature_hex"],
        )


def evaluate_go_no_go(
    req: GoNoGoRequest,
    librarian: LibrarianClient,
    attestation_secret: bytes,
    now_ts: int | None = None,
    max_skew_s: int = 30,
) -> GoNoGoDecision:
    """Fail-closed go/no-go gate combining Librarian attestation and Quartermaster rules."""
    now = int(time.time()) if now_ts is None else now_ts
    reasons: list[str] = []

    if abs(now - req.issued_at) > max_skew_s:
        reasons.append("request_expired_or_skewed")

    try:
        att = librarian.attest_personnel(req)
    except (urllib.error.URLError, TimeoutError, ValueError, KeyError, json.JSONDecodeError) as exc:
        return GoNoGoDecision("NO-GO", req.request_id, req.user_id, req.vehicle_id, (f"librarian_unreachable:{type(exc).__name__}",))

    if att.request_id != req.request_id or att.user_id != req.user_id:
        reasons.append("attestation_subject_mismatch")

    if not verify_attestation_signature(att, attestation_secret):
        reasons.append("invalid_attestation_signature")

    if not att.credential_valid or att.active_status != "active":
        reasons.append(f"credential_inactive:{att.active_status}")

    if att.expires_at <= now:
        reasons.append("credential_expired")

    if att.division != req.division:
        reasons.append(f"division_mismatch:{att.division}!={req.division}")

    if req.mode not in att.allowed_modes:
        reasons.append(f"mode_not_authorized:{req.mode}")

    if att.clearance_level < req.min_clearance:
        reasons.append(f"insufficient_clearance:{att.clearance_level}<{req.min_clearance}")

    if att.assigned_vehicles and req.vehicle_id not in att.assigned_vehicles:
        reasons.append(f"vehicle_not_assigned:{req.vehicle_id}")

    decision: Literal["GO", "NO-GO"] = "GO" if not reasons else "NO-GO"
    return GoNoGoDecision(decision, req.request_id, req.user_id, req.vehicle_id, tuple(reasons))
