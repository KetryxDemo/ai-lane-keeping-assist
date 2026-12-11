"""Lane keeping safety monitor (swi-safety-monitor)."""

DISENGAGE_DEADLINE_MS = 200
CYCLE_MS = 20


class SafetyMonitor:
    def __init__(self):
        self.engaged = True
        self.reason = None
        self.disengage_latency_ms = None

    def step(self, loss_of_perception=False, torque_implausible=False, cycle_missed=False):
        """Run one monitor cycle. Returns the torque override (None = no override)."""
        fault = loss_of_perception or torque_implausible or cycle_missed
        if self.engaged and fault:
            self.engaged = False
            self.reason = (
                "loss_of_perception" if loss_of_perception
                else "torque_implausible" if torque_implausible
                else "cycle_missed"
            )
            self.disengage_latency_ms = CYCLE_MS  # acts in the cycle that sees the fault
        return None if self.engaged else 0.0
