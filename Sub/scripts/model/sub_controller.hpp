#pragma once

#include <string>

namespace annon::sub {

struct GuardrailDisclosure {
    bool bundled_filters_active = false;
    bool output_clamping_enabled = false;
    std::string fallback_mode = "none";
    std::string note = "Direct submarine control math with no hidden heading, depth, or spatial offset.";
};

struct SubState {
    double speed_mps = 0.0;
    double heading_deg = 0.0;
    double depth_m = 0.0;
    double rudder_angle_deg = 0.0;
    double dive_plane_deg = 0.0;
};

struct SubCommand {
    double propulsion_cmd = 0.0;   // Direct shaft/propulsion command
    double rudder_cmd_deg = 0.0;   // Direct rudder angle command in degrees
    double dive_plane_cmd_deg = 0.0; // Direct stern/bow plane angle command in degrees
    bool predeparture_ok = false;
    std::string status_reason;
    GuardrailDisclosure disclosure;
};

struct SubControlGains {
    double kp_speed = 0.4;
    double kp_heading = 0.75;
    double kp_depth = 0.35;
    double max_propulsion = 1.0;
    double max_rudder_deg = 30.0;
    double max_dive_plane_deg = 20.0;
};

SubCommand compute_sub_command(
    const SubState& current,
    double target_speed_mps,
    double target_heading_deg,
    double target_depth_m,
    const SubControlGains& gains,
    const GuardrailDisclosure& disclosure);

} // namespace annon::sub
