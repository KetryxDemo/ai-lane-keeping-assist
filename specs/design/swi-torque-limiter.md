---
itemId: swi-torque-limiter
itemType: Software Item Spec
itemFulfills: KXITM2JN17KVZR49G1BY9SNZHPG8Y44,KXITM5BFENJVA8Z90BSW5SAWH3YQP1D
ASIL: ASIL D
ASIL Capability: ASIL D
---

# Steering torque limiter

Last software stage before the steering actuator. Clamps the torque request to 3.0 Nm in either direction and limits its rate of change to 5.0 Nm/s. The limits are compile-time constants and are covered by the safety goal on driver controllability.

Implemented in `src/lka/torque_limiter.py`.

## Item fields

### Description

Last software stage before the steering actuator. Clamps the torque request to 3.0 Nm in either direction and limits its rate of change to 5.0 Nm/s. The limits are compile-time constants and are covered by the safety goal on driver controllability.

Implemented in `src/lka/torque_limiter.py`.

### Inputs

Raw steering torque request, previous limited request, control cycle time.

### Outputs

Limited steering torque request in Nm.
