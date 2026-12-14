---
itemId: req-weather-full-authority-band
itemType: Requirement
ASIL: ASIL B
---

# Full steering authority at good visibility, linear ramp below it

When the camera visibility score is 0.8 or higher, the lane keeping assist shall apply full steering authority (scale factor 1.0). Between the disengage threshold of 0.3 and 0.8, the authority scale factor shall rise linearly from 0.0 to 1.0 with visibility.

## Item fields

### Description

When the camera visibility score is 0.8 or higher, the lane keeping assist shall apply full steering authority (scale factor 1.0). Between the disengage threshold of 0.3 and 0.8, the authority scale factor shall rise linearly from 0.0 to 1.0 with visibility.

### Rationale

Implemented by `authority_scale` in `src/lka/weather_degradation.py` (`FULL_AUTHORITY_VISIBILITY = 0.8`). The existing weather requirement covers scaling authority down and disengaging below 0.3, but not the threshold at which full authority is kept or the shape of the scaling curve.
