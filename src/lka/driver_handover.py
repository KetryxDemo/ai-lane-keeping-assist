"""Driver handover and hands-on supervision (swi-driver-handover)."""

HANDS_OFF_WARN_S = 15
HANDS_OFF_AUDIBLE_S = 30
HANDS_OFF_DISENGAGE_S = 45


def takeover_request(engaged, driver_commanded):
    """Visual and audible takeover request on any disengage the driver did not command."""
    active = (not engaged) and (not driver_commanded)
    return {"visual": active, "audible": active}


def hands_on_warning_level(hands_off_s):
    """0 = none, 1 = visual, 2 = visual + audible, 3 = disengage with takeover request."""
    if hands_off_s >= HANDS_OFF_DISENGAGE_S:
        return 3
    if hands_off_s >= HANDS_OFF_AUDIBLE_S:
        return 2
    if hands_off_s >= HANDS_OFF_WARN_S:
        return 1
    return 0
