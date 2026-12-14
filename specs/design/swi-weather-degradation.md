---
itemId: swi-weather-degradation
itemType: Software Item Spec
itemFulfills: KXITM7TXC3HHY3D8MVTTDVGR8V91A9K,req-weather-full-authority-band
ASIL: ASIL B
---

# Adverse weather degradation module

Estimates how much rain, snow or glare is degrading the front camera image and scales down lane keeping authority as visibility drops. Below a visibility score of 0.3 it asks the safety monitor to disengage. The visibility estimate comes from a second neural network trained on labelled weather footage.

Implemented in `src/lka/weather_degradation.py`.

## Item fields

### Description

Estimates how much rain, snow or glare is degrading the front camera image and scales down lane keeping authority as visibility drops. Below a visibility score of 0.3 it asks the safety monitor to disengage. The visibility estimate comes from a second neural network trained on labelled weather footage.

Implemented in `src/lka/weather_degradation.py`.

### Inputs

Front camera frame, wiper state, ambient light sensor.

### Outputs

Visibility score between 0 and 1, authority scale factor between 0 and 1, disengage request.
