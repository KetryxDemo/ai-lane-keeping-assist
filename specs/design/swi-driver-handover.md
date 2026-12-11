---
itemId: swi-driver-handover
itemType: Software Item Spec
itemFulfills: KXITM7X96S5GPDK9RERHPJBJXCY0AVC,KXITM4MM61KXM2186DTFPNKXZ97R7GN
ASIL: ASIL B
ASIL Capability: ASIL B
---

# Driver handover and hands-on supervision

Raises the visual and audible takeover request whenever lane keeping disengages without a driver command, and escalates hands-off warnings at 15 s, 30 s and 45 s without driver torque on the wheel.

Implemented in `src/lka/driver_handover.py`.

## Item fields

### Description

Raises the visual and audible takeover request whenever lane keeping disengages without a driver command, and escalates hands-off warnings at 15 s, 30 s and 45 s without driver torque on the wheel.

Implemented in `src/lka/driver_handover.py`.

### Inputs

Engaged state and disengage reason from the safety monitor, driver steering torque.

### Outputs

Takeover request, hands-on warning level, disengage request at 45 s.
