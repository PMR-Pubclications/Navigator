from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import os
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

Division = Literal["police", "fire", "ems", "municipal_logistics"]
OperateMode = Literal["drive", "fly", "pilot"]


@dataclass(frozen=True)
class CredentialRecord:
    user_id: str
    division: Division
    allowed_modes: tuple[OperateMode, ...]
    clearance_level: int
    expires_at: int
    assigned_vehicles: tuple[str, ...]
    signature_hex: str


@dataclass(frozen=True)
class VehicleSpec:
    vehicle_id: str
    division: Division
    mode: OperateMode
    min_clearance: int


def sign_credential_payload(payload: dict, secret: bytes) -> str:
    """Compute HMAC-SHA256 over a canonical credential payload."""
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hmac.new(secret, canonical, hashlib.sha256).hexdigest()


def verify_operator_for_vehicle(
    cred: CredentialRecord,
    vehicle: VehicleSpec,
    signing_secret: bytes,
    now_ts: int | None = None,
) -> tuple[bool, str]:
    """Verify credential signature, expiration, division, mode, clearance, and assignment."""
    now = int(time.time()) if now_ts is None else now_ts

    unsigned = {
        "user_id": cred.user_id,
        "division": cred.division,
        "allowed_modes": list(cred.allowed_modes),
        "clearance_level": cred.clearance_level,
        "expires_at": cred.expires_at,
        "assigned_vehicles": list(cred.assigned_vehicles),
    }
    expected_sig = sign_credential_payload(unsigned, signing_secret)
    if not hmac.compare_digest(expected_sig, cred.signature_hex):
        return False, "invalid_signature"

    if cred.expires_at <= now:
        return False, "credential_expired"

    if cred.division != vehicle.division:
        return False, f"division_mismatch:{cred.division}!={vehicle.division}"

    if vehicle.mode not in cred.allowed_modes:
        return False, f"mode_not_authorized:{vehicle.mode}"

    if cred.clearance_level < vehicle.min_clearance:
        return False, f"insufficient_clearance:{cred.clearance_level}<{vehicle.min_clearance}"

    if cred.assigned_vehicles and vehicle.vehicle_id not in cred.assigned_vehicles:
        return False, f"vehicle_not_assigned:{vehicle.vehicle_id}"

    return True, "authorized"


def hash_repo_tree(repo_root: Path) -> dict[str, str]:
    """Compute SHA-256 hashes for every regular file in the repository (excluding .git)."""
    root = repo_root.resolve()
    manifest: dict[str, str] = {}
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        rel = path.relative_to(root).as_posix()
        if rel.startswith(".git/") or rel == ".git":
            continue
        h = hashlib.sha256()
        with path.open("rb") as f:
            while chunk := f.read(65536):
                h.update(chunk)
        manifest[rel] = h.hexdigest()
    return manifest


def check_repo_drift(repo_root: Path, baseline_path: Path) -> dict[str, list[str]]:
    """Compare current repo file hashes against a pinned baseline JSON manifest."""
    expected: dict[str, str] = json.loads(baseline_path.read_text(encoding="utf-8"))
    current = hash_repo_tree(repo_root)

    added = sorted(k for k in current if k not in expected)
    removed = sorted(k for k in expected if k not in current)
    modified = sorted(k for k in current if k in expected and current[k] != expected[k])
    return {"added": added, "removed": removed, "modified": modified}


def main() -> None:
    parser = argparse.ArgumentParser(description="TheQuarterMaster: Vehicle auth & Navigator repo guard.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init-baseline", help="Write a SHA-256 baseline manifest for Navigator.")
    p_init.add_argument("--repo", type=Path, required=True)
    p_init.add_argument("--out", type=Path, required=True)

    p_guard = sub.add_parser("guard", help="Check Navigator repository for drift.")
    p_guard.add_argument("--repo", type=Path, required=True)
    p_guard.add_argument("--baseline", type=Path, required=True)

    p_verify = sub.add_parser("verify-json", help="Verify an operator/vehicle authorization request JSON.")
    p_verify.add_argument("--request", type=Path, required=True)
    p_verify.add_argument("--secret-env", default="QUARTERMASTER_HMAC_SECRET")

    args = parser.parse_args()

    if args.cmd == "init-baseline":
        manifest = hash_repo_tree(args.repo)
        args.out.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(f"[BASELINE] Wrote {len(manifest)} file hashes -> {args.out}")

    elif args.cmd == "guard":
        drift = check_repo_drift(args.repo, args.baseline)
        has_drift = any(drift.values())
        print(json.dumps({"status": "drift_detected" if has_drift else "clean", "drift": drift}, indent=2))
        if has_drift:
            raise SystemExit(2)

    elif args.cmd == "verify-json":
        secret_raw = os.environ.get(args.secret_env, "").encode("utf-8")
        if not secret_raw:
            raise RuntimeError(f"Missing signing secret in env var: {args.secret_env}")
        data = json.loads(args.request.read_text(encoding="utf-8"))
        cred_d = data["credential"]
        veh_d = data["vehicle"]
        cred = CredentialRecord(
            user_id=cred_d["user_id"],
            division=cred_d["division"],
            allowed_modes=tuple(cred_d["allowed_modes"]),
            clearance_level=int(cred_d["clearance_level"]),
            expires_at=int(cred_d["expires_at"]),
            assigned_vehicles=tuple(cred_d.get("assigned_vehicles", [])),
            signature_hex=cred_d["signature_hex"],
        )
        veh = VehicleSpec(
            vehicle_id=veh_d["vehicle_id"],
            division=veh_d["division"],
            mode=veh_d["mode"],
            min_clearance=int(veh_d["min_clearance"]),
        )
        ok, reason = verify_operator_for_vehicle(cred, veh, secret_raw)
        print(json.dumps({"authorized": ok, "reason": reason, "user": cred.user_id, "vehicle": veh.vehicle_id}))
        if not ok:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
