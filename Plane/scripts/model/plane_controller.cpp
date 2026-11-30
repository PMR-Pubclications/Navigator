#include "plane_controller.hpp"

#include <cmath>

namespace annon::plane {

namespace {

bool is_finite_all(
    double a, double b, double c, double d, double e,
    double f, double g, double h, double i, double j, double k) {
    return std::isfinite(a) && std::isfinite(b) && std::isfinite(c) &&
           std::isfinite(d) && std::isfinite(e) && std::isfinite(f) &&
           std::isfinite(g) && std::isfinite(h) && std::isfinite(i) &&
           std::isfinite(j) && std::isfinite(k);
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

PlaneCommand compute_plane_command(
    const PlaneState& current,
    double target_airspeed_mps,
    double target_heading_deg,
    double target_altitude_m,
    const PlaneControlGains& gains,
    const GuardrailDisclosure& disclosure) {
    PlaneCommand cmd;
    cmd.disclosure = disclosure;

    if (!is_finite_all(
            current.airspeed_mps,
            current.heading_deg,
            current.altitude_m,
            current.bank_angle_deg,
            target_airspeed_mps,
            target_heading_deg,
            target_altitude_m,
            gains.kp_airspeed,
            gains.kp_heading,
            gains.kp_altitude,
            gains.max_bank_deg)) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Non-finite plane state, target, or gain input.";
        return cmd;
    }

    if (!std::isfinite(gains.max_throttle) || !std::isfinite(gains.max_pitch_deg) ||
        gains.max_throttle < 0.0 || gains.max_bank_deg < 0.0 || gains.max_pitch_deg < 0.0) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Invalid or negative limit configured in PlaneControlGains.";
        return cmd;
    }

    const double speed_err_mps = target_airspeed_mps - current.airspeed_mps;
    const double heading_err_deg = normalize_heading_error_deg(
        target_heading_deg, current.heading_deg);
    const double altitude_err_m = target_altitude_m - current.altitude_m;

    double throttle = gains.kp_airspeed * speed_err_mps;
    double bank_deg = gains.kp_heading * heading_err_deg;
    double pitch_deg = gains.kp_altitude * altitude_err_m;

    if (disclosure.output_clamping_enabled) {
        throttle = clamp_value(throttle, 0.0, gains.max_throttle);
        bank_deg = clamp_value(bank_deg, -gains.max_bank_deg, gains.max_bank_deg);
        pitch_deg = clamp_value(pitch_deg, -gains.max_pitch_deg, gains.max_pitch_deg);
    }

    cmd.throttle_cmd = throttle;
    cmd.bank_cmd_deg = bank_deg;
    cmd.pitch_cmd_deg = pitch_deg;
    cmd.predeparture_ok = true;
    cmd.status_reason = "OK: Direct unmasked plane control calculation complete.";
    return cmd;
}

} // namespace annon::plane
