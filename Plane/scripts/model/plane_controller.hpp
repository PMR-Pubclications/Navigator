#pragma once

#include <string>

namespace annon::plane {

struct GuardrailDisclosure {
    bool bundled_filters_active = false;
    bool output_clamping_enabled = false;
    std::string fallback_mode = "none";
    std::string note = "Direct plane control math with no hidden heading, altitude, or spatial offset.";
};

struct PlaneState {
    double airspeed_mps = 0.0;
    double heading_deg = 0.0;
    double altitude_m = 0.0;
    double bank_angle_deg = 0.0;
};

struct PlaneCommand {
    double throttle_cmd = 0.0;       // Direct thrust/throttle command
    double bank_cmd_deg = 0.0;       // Direct bank/roll angle command in degrees
    double pitch_cmd_deg = 0.0;      // Direct pitch/climb angle command in degrees
    bool predeparture_ok = false;
    std::string status_reason;
    GuardrailDisclosure disclosure;
};

struct PlaneControlGains {
    double kp_airspeed = 0.35;
    double kp_heading = 0.85;
    double kp_altitude = 0.25;
    double max_throttle = 1.0;
    double max_bank_deg = 30.0;
    double max_pitch_deg = 15.0;
};

PlaneCommand compute_plane_command(
    const PlaneState& current,
    double target_airspeed_mps,
    double target_heading_deg,
    double target_altitude_m,
    const PlaneControlGains& gains,
    const GuardrailDisclosure& disclosure);

} // namespace annon::plane
