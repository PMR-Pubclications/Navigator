#pragma once

#include <string>

namespace annon::boat {

struct GuardrailDisclosure {
    bool bundled_filters_active = false;
    bool output_clamping_enabled = false;
    std::string fallback_mode = "none";
    std::string note = "Direct boat control math with no hidden heading, rudder, or spatial offset.";
};

struct BoatState {
    double speed_mps = 0.0;
    double heading_deg = 0.0;
    double rudder_angle_deg = 0.0;
};

struct BoatCommand {
    double throttle_cmd = 0.0;    // Direct forward propulsion command
    double reverse_cmd = 0.0;     // Direct astern/braking command
    double rudder_cmd_deg = 0.0;  // Direct rudder angle command in degrees
    bool predeparture_ok = false;
    std::string status_reason;
    GuardrailDisclosure disclosure;
};

struct BoatControlGains {
    double kp_speed = 0.4;
    double kp_heading = 0.75;
    double max_throttle = 1.0;
    double max_reverse = 1.0;
    double max_rudder_deg = 30.0;
};

BoatCommand compute_boat_command(
    const BoatState& current,
    double target_speed_mps,
    double target_heading_deg,
    const BoatControlGains& gains,
    const GuardrailDisclosure& disclosure);

} // namespace annon::boat
