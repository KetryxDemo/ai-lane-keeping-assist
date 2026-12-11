Feature: Lateral control

  @automated @id:tc-torque-follows-offset @tests:swi-lateral-controller @tests:KXITM113G2PGB9F9WEAKFHT6W2PZQ2W
  Scenario: Steering torque follows lane offset and heading error
    Given the vehicle is 0.4 m left of the lane centre at 100 km/h
    When the lateral controller computes a torque request
    Then the torque request steers toward the lane centre

  @automated @id:tc-torque-clamped @tests:swi-torque-limiter @tests:KXITM2JN17KVZR49G1BY9SNZHPG8Y44
  Scenario: Steering torque request is clamped at 3 Nm
    Given a raw torque request of 7.5 Nm
    When the torque limiter processes the request in steady state
    Then the limited torque request is 3.0 Nm

  @automated @id:tc-torque-rate-limited @tests:swi-torque-limiter @tests:KXITM5BFENJVA8Z90BSW5SAWH3YQP1D
  Scenario: Steering torque rate is limited to 5 Nm per second
    Given a previous torque request of 0.0 Nm
    When a raw torque request of 2.0 Nm arrives in a 20 ms control cycle
    Then the limited torque request changes by at most 0.1 Nm
