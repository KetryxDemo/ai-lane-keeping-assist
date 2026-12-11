---
itemId: swi-lane-perception
itemType: Software Item Spec
itemFulfills: KXITM423E5XVWPG8BERJ4TF16F6YDQ9
ASIL: ASIL B
ASIL Capability: ASIL B
---

# Lane perception inference module

Runs the lane detection neural network on each front-camera frame and converts the network output into a left and a right lane boundary, each a third-order polynomial in vehicle coordinates with a confidence score between 0 and 1. Runs once per camera frame at 30 Hz. The trained model is a versioned artifact; this module owns pre-processing, inference and post-processing.

Implemented in `src/lka/perception.py`.

## Item fields

### Description

Runs the lane detection neural network on each front-camera frame and converts the network output into a left and a right lane boundary, each a third-order polynomial in vehicle coordinates with a confidence score between 0 and 1. Runs once per camera frame at 30 Hz. The trained model is a versioned artifact; this module owns pre-processing, inference and post-processing.

Implemented in `src/lka/perception.py`.

### Inputs

Front camera frame (1920 x 1080, 30 Hz), camera calibration, vehicle speed.

### Outputs

Left and right lane boundary polynomial coefficients, one confidence score per boundary, frame timestamp.
