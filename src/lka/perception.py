"""Lane perception inference module (swi-lane-perception)."""
from dataclasses import dataclass


@dataclass
class LaneBoundary:
    coefficients: tuple  # third-order polynomial, vehicle coordinates
    confidence: float    # 0..1


def clamp01(x):
    return max(0.0, min(1.0, x))


def infer_lanes(frame):
    """Run the lane detection model on one frame.

    The trained network is a versioned artifact loaded at start-up; here its
    output is represented by the frame's marking quality so the pipeline can be
    exercised in CI without the model weights.
    """
    quality = clamp01(frame.get("marking_quality", 0.0))
    half_width = frame.get("lane_width_m", 3.6) / 2.0
    left = LaneBoundary((half_width, 0.0, 0.0, 0.0), clamp01(quality))
    right = LaneBoundary((-half_width, 0.0, 0.0, 0.0), clamp01(quality * 0.98))
    return left, right
