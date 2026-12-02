from dataclasses import dataclass
from typing import Any, Dict
from urllib.parse import quote, unquote, urlencode, urlparse

PLANE_TURRET_URL = (
    "https://github.com/Tole1775/Navigator/blob/main/Plane%2Fscripts%2Fmodel%2Fsub_turret_hook.hpp%20%2F%20.cpp"
)
SUB_TURRET_URL = (
    "https://github.com/Tole1775/Navigator/blob/main/Sub%2Fscripts%2Fmodel%2Fsub_turret_hook.hpp%20%2F%20.cpp"
)

DOMAIN_TURRET_URLS: Dict[str, str] = {
    "plane": PLANE_TURRET_URL,
    "sub": SUB_TURRET_URL,
}


@dataclass
class ManipulatedTurretUrl:
    domain: str
    exact_source_url: str
    decoded_path: str
    normalized_repo_path: str
    user_bound_url: str
    guardrail_disclosure: Dict[str, Any]


def manipulate_turret_url_with_ui_data(
    domain: str,
    specs: Dict[str, Any],
    trip_km: float = 0.0,
) -> ManipulatedTurretUrl:
    """Manipulate the domain's embedded turret hook URL using UI user input data."""
    norm_domain = (domain or "sub").strip().lower()
    exact_url = DOMAIN_TURRET_URLS.get(norm_domain, SUB_TURRET_URL)

    parsed = urlparse(exact_url)
    decoded_path = unquote(parsed.path)
    normalized_repo_path = decoded_path.replace(" / ", "/").replace("//", "/")

    params = {
        "domain": norm_domain,
        "make": str(specs.get("make", "")).strip(),
        "model": str(specs.get("model", "")).strip(),
        "length_m": specs.get("length_m", 0.0),
        "weight_kg": specs.get("curb_weight_kg", 0.0),
        "fuel_l": specs.get("fuel_load_l", 0.0),
        "mount_fwd_m": specs.get("cam_mount_fwd_m", 0.0),
        "mount_lat_m": specs.get("cam_mount_lat_m", 0.0),
        "mount_vert_m": specs.get("cam_mount_vert_m", 0.0),
        "pan_deg": specs.get("cam_pan_deg", 0.0),
        "tilt_deg": specs.get("cam_tilt_deg", 0.0),
        "trip_km": trip_km,
    }
    query_str = urlencode({k: v for k, v in params.items() if v != ""}, quote_via=quote)
    user_bound_url = f"{exact_url}#{query_str}" if query_str else exact_url

    return ManipulatedTurretUrl(
        domain=norm_domain,
        exact_source_url=exact_url,
        decoded_path=decoded_path,
        normalized_repo_path=normalized_repo_path,
        user_bound_url=user_bound_url,
        guardrail_disclosure={
            "bundled_filters_active": False,
            "spatial_offset_applied": False,
            "output_clamping_enabled": False,
            "note": "URL manipulated directly from UI inputs with no hidden offset.",
        },
    )
