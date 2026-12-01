# ProjectFlow QA test strategy

The official compatibility target is [ProjectFlow v1.0.0-beta.1](official-beta-compatibility.md). Keep the dated staged-runtime results and exact-beta results separate. Rerun only the affected contract and workflow checks before live acceptance on fresh synthetic fixtures.

## Risk and prioritization

Rank each requirement by impact and likelihood with product and engineering. Consider core workflow availability, data integrity, permission boundaries, and tenant separation. Agree which checks belong in smoke, regression, and release review.

## Test design and levels

| Level | Proposed focus | Inputs to confirm |
| --- | --- | --- |
| UI and exploratory | Critical journeys, boundaries, and error recovery | Workflow acceptance criteria and browser support |
| API | Documented contracts, validation, and access decisions | Routes, schemas, and role expectations |
| Database | Data integrity and migration verification | Schema, constraints, fixtures, and disposable environment availability |
| Security | Expected sign-in, sign-out, permissions, and tenant separation | Approved accounts, role matrix, and tenant fixtures |
| Performance | Response times, throughput, and errors under an agreed workload | Workload model, environment, and thresholds |

## Automation and execution

Record automation candidates, runner ownership, execution triggers, and the smoke-to-regression sequence. Select stable assertions and reproducible fixtures. Investigate flaky checks and record any temporary quarantine with an owner and review date.

## Evidence and defects

Capture the case ID, build, environment, outcome, and sanitized evidence reference. Classify defects by impact and urgency during triage. Agree evidence access and retention before enabling CI uploads.

## Review cadence

Record strategy owner, reviewers, and review dates. Revisit scope when requirements, risks, or supported environments change.
