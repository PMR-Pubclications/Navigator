#pragma once

#include <string>

namespace annon::drive {

struct GuardrailDisclosure {
    bool bundled_filters_active = false;
    bool output_clamping_enabled = false;
    std::string fallback_mode = "none";
    std::string note = "Direct control math with no hidden spatial or steering offset.";
};

struct VehicleState {
    double speed_mps = 0.0;
    double heading_deg = 0.0;
    double steering_angle_deg = 0.0;
};

struct DrivingCommand {
    double throttle_cmd = 0.0;     // Direct proportional output
    double brake_cmd = 0.0;        // Direct proportional output
    double steering_cmd_deg = 0.0; // Direct steering angle command in degrees
    bool predeparture_ok = false;
    std::string status_reason;
    GuardrailDisclosure disclosure;
};

struct ControlGains {
    double kp_speed = 0.5;
    double kp_heading = 0.8;
    double max_throttle = 1.0;
    double max_brake = 1.0;
    double max_steer_deg = 35.0;
};

DrivingCommand compute_driving_command(
    const VehicleState& current,
    double target_speed_mps,
    double target_heading_deg,
    const ControlGains& gains,
    const GuardrailDisclosure& disclosure);

} // namespace annon::drive
