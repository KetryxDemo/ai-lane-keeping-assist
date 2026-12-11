"""Steering torque limiter (swi-torque-limiter)."""

MAX_TORQUE_NM = 3.0
MAX_TORQUE_RATE_NM_PER_S = 5.0


def limit(raw_nm, previous_nm, cycle_s):
    """Clamp the torque request and limit its rate of change."""
    max_step = MAX_TORQUE_RATE_NM_PER_S * cycle_s
    step = max(-max_step, min(max_step, raw_nm - previous_nm))
    limited = previous_nm + step
    return max(-MAX_TORQUE_NM, min(MAX_TORQUE_NM, limited))


def limit_steady_state(raw_nm):
    """Limited request once the rate limiter has settled."""
    return max(-MAX_TORQUE_NM, min(MAX_TORQUE_NM, raw_nm))
