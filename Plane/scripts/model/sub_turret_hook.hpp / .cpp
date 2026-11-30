#pragma once

#include <cmath>
#include <string>

namespace annon::sub {

struct TurretGuardrailDisclosure {
    bool bundled_filters_active = false;
    bool angle_clamping_enabled = false;
    std::string fallback_mode = "none";
    std::string note = "Direct turret angle calculation from submarine state with no hidden offset.";
};

struct TurretTargetRequest {
    std::string craft_platform = "submarine";
    double target_azimuth_deg = 0.0;   // Desired pan/azimuth in degrees
    double target_elevation_deg = 0.0; // Desired tilt/elevation in degrees
    double min_pan_deg = -170.0;
    double max_pan_deg = 170.0;
    double min_tilt_deg = -45.0;
    double max_tilt_deg = 45.0;
    bool predeparture_ok = false;
    std::string status_reason;
    TurretGuardrailDisclosure disclosure;
};

inline double normalize_deg_180(double angle_deg) {
    double wrapped = std::fmod(angle_deg + 180.0, 360.0);
    if (wrapped < 0.0) {
        wrapped += 360.0;
    }
    return wrapped - 180.0;
}

inline TurretTargetRequest build_sub_turret_request(
    double sub_heading_deg,
    double sub_depth_m,
    double desired_bearing_deg,
    double desired_elevation_deg,
    const TurretGuardrailDisclosure& disclosure = {}) {
    TurretTargetRequest req;
    req.craft_platform = "submarine";
    req.disclosure = disclosure;

    if (!std::isfinite(sub_heading_deg) || !std::isfinite(sub_depth_m) ||
        !std::isfinite(desired_bearing_deg) || !std::isfinite(desired_elevation_deg) ||
        sub_depth_m < 0.0) {
        req.predeparture_ok = false;
        req.status_reason = "REJECTED: Non-finite angle/depth or negative submarine depth.";
        return req;
    }

    // Direct relative azimuth from submarine heading; elevation passed unmasked
    req.target_azimuth_deg = normalize_deg_180(desired_bearing_deg - sub_heading_deg);
    req.target_elevation_deg = desired_elevation_deg;
    req.predeparture_ok = true;
    req.status_reason = "OK: Direct unmasked submarine camera turret request ready.";
    return req;
}

} // namespace annon::sub
