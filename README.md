# AI Lane Keeping Assist (LKA-AI)

Camera-based lane keeping assist software: a lane detection model, a lateral controller,
a steering torque limiter, a safety monitor and driver handover.

| Folder | What lives there |
|---|---|
| `specs/design/` | Software item specs, one per component, with ASIL. Ketryx reads these as items. |
| `features/` | Acceptance tests in Gherkin. Each scenario is a test case in Ketryx. |
| `src/lka/` | The software. |
| `tests/` | Step definitions that run the scenarios with pytest-bdd. |

Requirements, hazards, hazardous events and safety goals live in Ketryx. Specs and tests trace
to them by item id.

Run the tests:

    pip install -r requirements.txt
    pytest --cucumberjson=reports/cucumber.json
