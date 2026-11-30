#include "sub_controller.hpp"

#include <cmath>

namespace annon::sub {

namespace {

bool is_finite_all(
    double a, double b, double c, double d, double e,
    double f, double g, double h, double i, double j, double k, double l) {
    return std::isfinite(a) && std::isfinite(b) && std::isfinite(c) &&
           std::isfinite(d) && std::isfinite(e) && std::isfinite(f) &&
           std::isfinite(g) && std::isfinite(h) && std::isfinite(i) &&
           std::isfinite(j) && std::isfinite(k) && std::isfinite(l);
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

SubCommand compute_sub_command(
    const SubState& current,
    double target_speed_mps,
    double target_heading_deg,
    double target_depth_m,
    const SubControlGains& gains,
    const GuardrailDisclosure& disclosure) {
    SubCommand cmd;
    cmd.disclosure = disclosure;

    if (!is_finite_all(
            current.speed_mps,
            current.heading_deg,
            current.depth_m,
            current.rudder_angle_deg,
            current.dive_plane_deg,
            target_speed_mps,
            target_heading_deg,
            target_depth_m,
            gains.kp_speed,
            gains.kp_heading,
            gains.kp_depth,
            gains.max_propulsion)) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Non-finite submarine state, target, or gain input.";
        return cmd;
    }

    if (!std::isfinite(gains.max_rudder_deg) || !std::isfinite(gains.max_dive_plane_deg) ||
        gains.max_propulsion < 0.0 || gains.max_rudder_deg < 0.0 ||
        gains.max_dive_plane_deg < 0.0 || current.depth_m < 0.0 || target_depth_m < 0.0) {
        cmd.predeparture_ok = false;
        cmd.status_reason = "REJECTED: Invalid or negative depth/limit value in submarine inputs.";
        return cmd;
    }

    const double speed_err_mps = target_speed_mps - current.speed_mps;
    const double heading_err_deg = normalize_heading_error_deg(
        target_heading_deg, current.heading_deg);
    const double depth_err_m = target_depth_m - current.depth_m;

    double propulsion = gains.kp_speed * speed_err_mps;
    double rudder_deg = gains.kp_heading * heading_err_deg;
    double dive_plane_deg = gains.kp_depth * depth_err_m;

    if (disclosure.output_clamping_enabled) {
        propulsion = clamp_value(propulsion, -gains.max_propulsion, gains.max_propulsion);
        rudder_deg = clamp_value(rudder_deg, -gains.max_rudder_deg, gains.max_rudder_deg);
        dive_plane_deg = clamp_value(
            dive_plane_deg, -gains.max_dive_plane_deg, gains.max_dive_plane_deg);
    }

    cmd.propulsion_cmd = propulsion;
    cmd.rudder_cmd_deg = rudder_deg;
    cmd.dive_plane_cmd_deg = dive_plane_deg;
    cmd.predeparture_ok = true;
    cmd.status_reason = "OK: Direct unmasked submarine control calculation complete.";
    return cmd;
}

} // namespace annon::sub
