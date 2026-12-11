---
itemId: swi-safety-monitor
itemType: Software Item Spec
itemFulfills: KXITM6FTMZZA8449JRR8W938DCJK0Y5
ASIL: ASIL B
ASIL Capability: ASIL B
---

# Lane keeping safety monitor

Supervises perception validity, torque plausibility and control-cycle timing. On any fault it forces the torque request to zero and disengages lane keeping within 200 ms.

Implemented in `src/lka/safety_monitor.py`.

## Item fields

### Description

Supervises perception validity, torque plausibility and control-cycle timing. On any fault it forces the torque request to zero and disengages lane keeping within 200 ms.

Implemented in `src/lka/safety_monitor.py`.

### Inputs

Perception-valid and loss-of-perception flags, limited torque request, control cycle heartbeat.

### Outputs

Engaged or disengaged state, disengage reason, zero-torque override.
