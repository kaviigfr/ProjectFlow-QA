# Read-only review of existing ProjectFlow tests

The source review used original revision `00a7c8c5fdad1f68b2c547f95aeee9eddd143d12`. The revision contains 23 backend Java test files and 39 frontend files named `*.test.mjs`. File counts describe the review scope rather than executed tests or code coverage.

- Backend unit-oriented tests include pagination defaults and cursor serialization, invitation admission and delivery decisions, profile identity diagnostics, and invitation cryptography boundaries.
- Backend MVC slices cover API admission and ES256 authentication. Testcontainers integration suites cover persistence and organization, task, sprint, team, collaboration, and chat behavior. Those suites use separate application-side test infrastructure.
- Frontend tests include auth-flow and error handling, theme helpers, role and scope parsing, and browser interaction tests for projects, tasks, team, messaging, activity and layout.
- The staged runtime lacks portions of the reviewed My Tasks and Activity test coverage described in the [QA baseline](qa-runtime-baseline.md). The Batch 3 independent live checks add evidence for specific role and ownership boundaries.

The original application tests were inspected without executing them or modifying their source. The new JUnit and Mockito checks exercise QA framework components only. No application unit test result or code coverage metric is attributed to this module.
