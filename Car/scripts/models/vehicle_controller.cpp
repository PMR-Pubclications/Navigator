#include "vehicle_controller.hpp"

#include <cmath>

namespace annon::drive {

namespace {

bool is_finite_all(
    double a, double b, double c, double d, double e, double f, double g, double h) {
    return std::isfinite(a) && std::isfinite(b) && std::isfinite(c) &&
           std::isfinite(d) && std::isfinite(e) && std::isfinite(f) &&
           std::isfinite(g) && std::isfinite(h);
}

double normalize_heading_error_deg(double target_deg, double current_deg) {
    double diff = std::fmod((target_deg - current_deg) + 180.0, 360.0);
    if (diff < 0.0) {
        diff += 360.0;
    }
    return diff - 180.0;
}

double clamp_value(double val, double min_val, double max_val) {
    if (val < min_val) {
        return min_val;
    }
    if (val > max_val) {
        return max_val;
    }
    return val;
}

} // namespace

DrivingCommand compute_driving_command(
    const VehicleState& current,
    double target_speed_mps,
    double target_heading_deg,
    const ControlGains& gains,
    const GuardrailDisclosure& disclosure) {
    DrivingCommand cmd;
    cmd.disclosure = disclosure;

    if (!is_finite_all(
            current.speed_mps,
            current.heading_deg,
            current.steering_angle_deg,
            target_speed_mps,
            target_heading_deg,
            gains.kp_speed,
            gains.kp_heading,
            gains.max_steer_deg)) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Non-finite state, target, or gain input.";
        return cmd;
    }

    if (gains.max_steer_deg < 0.0 || gains.max_throttle < 0.0 || gains.max_brake < 0.0) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Negative limit configured in ControlGains.";
        return cmd;
    }

    const double speed_error = target_speed_mps - current.speed_mps;
    const double raw_accel_cmd = gains.kp_speed * speed_error;

    double throttle = 0.0;
    double brake = 0.0;
    if (raw_accel_cmd >= 0.0) {
        throttle = raw_accel_cmd;
        brake = 0.0;
    } else {
        throttle = 0.0;
        brake = -raw_accel_cmd;
    }

    const double heading_err_deg = normalize_heading_error_deg(
        target_heading_deg, current.heading_deg);
    double steer_deg = gains.kp_heading * heading_err_deg;

    if (disclosure.output_clamping_enabled) {
        throttle = clamp_value(throttle, 0.0, gains.max_throttle);
        brake = clamp_value(brake, 0.0, gains.max_brake);
        steer_deg = clamp_value(steer_deg, -gains.max_steer_deg, gains.max_steer_deg);
    }

    cmd.throttle_cmd = throttle;
    cmd.brake_cmd = brake;
    cmd.steering_cmd_deg = steer_deg;
    cmd.predeparture_ok = true;
    cmd.status_reason = "OK: Direct unmasked control calculation complete.";
    return cmd;
}

} // namespace annon::drive
