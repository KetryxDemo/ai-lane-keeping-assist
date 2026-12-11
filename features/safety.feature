Feature: Safety monitoring and driver handover

  @automated @id:tc-disengage-on-fault @tests:swi-safety-monitor @tests:KXITM6FTMZZA8449JRR8W938DCJK0Y5
  Scenario: Lane keeping disengages within 200 ms of a fault
    Given lane keeping is engaged
    When loss of perception is reported
    Then lane keeping is disengaged within 200 ms
    And the torque request is zero

  @automated @id:tc-takeover-request @tests:swi-driver-handover @tests:KXITM7X96S5GPDK9RERHPJBJXCY0AVC
  Scenario: A takeover request is raised when lane keeping disengages
    Given lane keeping disengaged because of a fault
    When the driver handover module runs
    Then a visual and audible takeover request is active

  @automated @id:tc-hands-off-escalation @tests:swi-driver-handover @tests:KXITM4MM61KXM2186DTFPNKXZ97R7GN
  Scenario: Hands-off warnings escalate after 15 seconds
    Given no driver torque has been sensed for 16 seconds
    When the driver handover module runs
    Then the hands-on warning level is 1
