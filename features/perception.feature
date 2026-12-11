Feature: Lane perception

  @automated @id:tc-lane-boundaries-reported @tests:swi-lane-perception @tests:KXITM423E5XVWPG8BERJ4TF16F6YDQ9
  Scenario: Lane boundaries are reported with a confidence score on clear markings
    Given a camera frame with clear lane markings
    When the lane perception module processes the frame
    Then it reports a left and a right lane boundary
    And each boundary has a confidence score between 0 and 1

  @automated @id:tc-low-confidence-rejected @tests:swi-confidence-gate @tests:KXITM0BK5QC5Y119TBAF894ZESYZTEC
  Scenario: Low-confidence lane boundaries are rejected
    Given a lane boundary with a confidence score of 0.55
    When the confidence gate checks the boundary
    Then the boundary is marked invalid
    And after 3 consecutive invalid frames loss of perception is reported
