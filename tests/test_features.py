import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from lka import confidence_gate, driver_handover, lateral_controller, perception, safety_monitor, torque_limiter

scenarios("../features")


@pytest.fixture
def ctx():
    return {}


# --- perception -----------------------------------------------------------
@given("a camera frame with clear lane markings")
def clear_frame(ctx):
    ctx["frame"] = {"marking_quality": 0.95, "lane_width_m": 3.6}


@when("the lane perception module processes the frame")
def run_perception(ctx):
    ctx["left"], ctx["right"] = perception.infer_lanes(ctx["frame"])


@then("it reports a left and a right lane boundary")
def has_boundaries(ctx):
    assert len(ctx["left"].coefficients) == 4 and len(ctx["right"].coefficients) == 4


@then("each boundary has a confidence score between 0 and 1")
def confidence_in_range(ctx):
    assert 0.0 <= ctx["left"].confidence <= 1.0 and 0.0 <= ctx["right"].confidence <= 1.0


@given(parsers.parse("a lane boundary with a confidence score of {score:f}"))
def low_boundary(ctx, score):
    ctx["boundary"] = perception.LaneBoundary((1.8, 0.0, 0.0, 0.0), score)
    ctx["gate"] = confidence_gate.ConfidenceGate()


@when("the confidence gate checks the boundary")
def gate_checks(ctx):
    ctx["valid"] = ctx["gate"].check(ctx["boundary"])


@then("the boundary is marked invalid")
def boundary_invalid(ctx):
    assert ctx["valid"] is False


@then(parsers.parse("after {n:d} consecutive invalid frames loss of perception is reported"))
def loss_reported(ctx, n):
    for _ in range(n - 1):
        ctx["gate"].check(ctx["boundary"])
    assert ctx["gate"].loss_of_perception


# --- control --------------------------------------------------------------
@given(parsers.parse("the vehicle is {offset:f} m left of the lane centre at {speed:d} km/h"))
def offset_state(ctx, offset, speed):
    ctx["offset"], ctx["speed"] = offset, speed


@when("the lateral controller computes a torque request")
def controller_runs(ctx):
    ctx["torque"] = lateral_controller.torque_request(ctx["offset"], 0.0, ctx["speed"])


@then("the torque request steers toward the lane centre")
def steers_to_centre(ctx):
    assert ctx["torque"] < 0


@given(parsers.parse("a raw torque request of {raw:f} Nm"))
def raw_request(ctx, raw):
    ctx["raw"] = raw


@when("the torque limiter processes the request in steady state")
def limiter_steady(ctx):
    ctx["limited"] = torque_limiter.limit_steady_state(ctx["raw"])


@then(parsers.parse("the limited torque request is {expected:f} Nm"))
def limited_is(ctx, expected):
    assert ctx["limited"] == pytest.approx(expected)


@given(parsers.parse("a previous torque request of {prev:f} Nm"))
def previous_request(ctx, prev):
    ctx["prev"] = prev


@when(parsers.parse("a raw torque request of {raw:f} Nm arrives in a {cycle:d} ms control cycle"))
def limiter_cycle(ctx, raw, cycle):
    ctx["limited"] = torque_limiter.limit(raw, ctx["prev"], cycle / 1000.0)


@then(parsers.parse("the limited torque request changes by at most {step:f} Nm"))
def step_limited(ctx, step):
    assert abs(ctx["limited"] - ctx["prev"]) <= step + 1e-9


# --- safety ---------------------------------------------------------------
@given("lane keeping is engaged")
def engaged(ctx):
    ctx["monitor"] = safety_monitor.SafetyMonitor()
    assert ctx["monitor"].engaged


@when("loss of perception is reported")
def loss_of_perception(ctx):
    ctx["override"] = ctx["monitor"].step(loss_of_perception=True)


@then(parsers.parse("lane keeping is disengaged within {deadline:d} ms"))
def disengaged_in_time(ctx, deadline):
    assert not ctx["monitor"].engaged
    assert ctx["monitor"].disengage_latency_ms <= deadline


@then("the torque request is zero")
def torque_zero(ctx):
    assert ctx["override"] == 0.0


@given("lane keeping disengaged because of a fault")
def disengaged_by_fault(ctx):
    ctx["engaged"], ctx["driver_commanded"] = False, False


@given(parsers.parse("no driver torque has been sensed for {seconds:d} seconds"))
def hands_off(ctx, seconds):
    ctx["hands_off_s"] = seconds


@when("the driver handover module runs")
def handover_runs(ctx):
    if "hands_off_s" in ctx:
        ctx["level"] = driver_handover.hands_on_warning_level(ctx["hands_off_s"])
    else:
        ctx["request"] = driver_handover.takeover_request(ctx["engaged"], ctx["driver_commanded"])


@then("a visual and audible takeover request is active")
def takeover_active(ctx):
    assert ctx["request"] == {"visual": True, "audible": True}


@then(parsers.parse("the hands-on warning level is {level:d}"))
def warning_level(ctx, level):
    assert ctx["level"] == level
