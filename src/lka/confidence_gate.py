"""Perception confidence gate (swi-confidence-gate)."""

CONFIDENCE_THRESHOLD = 0.70
MAX_INVALID_FRAMES = 3


class ConfidenceGate:
    def __init__(self):
        self.invalid_frames = 0

    def check(self, boundary):
        """Return True when the boundary may be used for steering."""
        valid = boundary.confidence >= CONFIDENCE_THRESHOLD
        self.invalid_frames = 0 if valid else self.invalid_frames + 1
        return valid

    @property
    def loss_of_perception(self):
        return self.invalid_frames >= MAX_INVALID_FRAMES
