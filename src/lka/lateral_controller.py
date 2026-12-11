"""Lateral controller (swi-lateral-controller)."""

K_OFFSET = 2.5    # Nm per metre of lateral offset
K_HEADING = 6.0   # Nm per radian of heading error


def torque_request(lateral_offset_m, heading_error_rad, speed_kph, authority_scale=1.0):
    """Raw steering torque request in Nm. Positive offset = vehicle left of centre.

    A positive offset gives a negative (rightward) torque, back toward the centre.
    Gains fall with speed so the response stays smooth on the motorway.
    """
    gain = 1.0 if speed_kph <= 80 else 80.0 / speed_kph
    # authority_scale comes from the adverse weather degradation module (0..1)
    return -authority_scale * gain * (K_OFFSET * lateral_offset_m + K_HEADING * heading_error_rad)
