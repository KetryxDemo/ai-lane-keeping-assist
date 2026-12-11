---
itemId: swi-confidence-gate
itemType: Software Item Spec
itemFulfills: KXITM0BK5QC5Y119TBAF894ZESYZTEC
ASIL: ASIL B
ASIL Capability: ASIL B
---

# Perception confidence gate

Checks every lane boundary against the 0.70 confidence threshold and marks boundaries below it invalid so they are never used for steering. Counts consecutive invalid frames and reports loss of perception to the safety monitor after three.

Implemented in `src/lka/confidence_gate.py`.

## Item fields

### Description

Checks every lane boundary against the 0.70 confidence threshold and marks boundaries below it invalid so they are never used for steering. Counts consecutive invalid frames and reports loss of perception to the safety monitor after three.

Implemented in `src/lka/confidence_gate.py`.

### Inputs

Lane boundaries with confidence scores from the lane perception module.

### Outputs

Validated lane boundaries, perception-valid flag, loss-of-perception flag.
