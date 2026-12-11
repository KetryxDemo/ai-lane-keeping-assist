"""Adverse weather degradation module (swi-weather-degradation)."""

DISENGAGE_VISIBILITY = 0.3
FULL_AUTHORITY_VISIBILITY = 0.8


def visibility_score(frame):
    """Visibility estimate between 0 and 1.

    The trained weather network is a versioned artifact loaded at start-up; here its
    output is represented by the frame's contrast so the pipeline can run in CI.
    """
    return max(0.0, min(1.0, frame.get("contrast", 1.0)))


def authority_scale(visibility):
    """Scale factor applied to the steering torque request."""
    if visibility <= DISENGAGE_VISIBILITY:
        return 0.0
    if visibility >= FULL_AUTHORITY_VISIBILITY:
        return 1.0
    return (visibility - DISENGAGE_VISIBILITY) / (FULL_AUTHORITY_VISIBILITY - DISENGAGE_VISIBILITY)


def disengage_requested(visibility):
    return visibility <= DISENGAGE_VISIBILITY
