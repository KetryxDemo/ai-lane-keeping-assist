---
itemId: swi-lateral-controller
itemType: Software Item Spec
itemFulfills: KXITM113G2PGB9F9WEAKFHT6W2PZQ2W
ASIL: ASIL D
ASIL Capability: ASIL D
---

# Lateral controller

Computes the raw steering torque request from the lateral offset to the lane centre and the heading error to the lane direction, with gains scheduled on vehicle speed. Output is a raw request; it is never sent to the actuator without passing the torque limiter.

Implemented in `src/lka/lateral_controller.py`.

## Item fields

### Description

Computes the raw steering torque request from the lateral offset to the lane centre and the heading error to the lane direction, with gains scheduled on vehicle speed. The request is multiplied by the authority scale factor from the adverse weather degradation module, so steering authority falls as camera visibility drops. Output is a raw request; it is never sent to the actuator without passing the torque limiter.

Implemented in `src/lka/lateral_controller.py`.

### Inputs

Validated lane boundaries, vehicle speed, yaw rate, authority scale factor from the adverse weather degradation module.

### Outputs

Raw steering torque request in Nm.
