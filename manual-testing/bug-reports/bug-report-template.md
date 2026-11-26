# Bug report template

| Field | Value |
| --- | --- |
| Defect ID | Pending |
| Summary | Describe the observed issue and impact |
| Environment | Build, isolated environment, browser or client, and timestamp |
| Severity | S1–S4 |
| Priority | P1–P4 |
| Preconditions | Approved fixture references, relevant role, and starting state |
| Reproducibility | Attempts and occurrences, or intermittent conditions |
| Evidence | Sanitized artifact reference, related case ID, and run ID |
| Status | New |
| Retest result | Pending |

## Reproduction steps

1. Record the starting location and action.
2. Record subsequent actions with synthetic inputs.

## Expected result

Describe the expected behavior and cite the requirement or approved specification.

## Actual result

Record the observation and user impact.

## Triage and retest

Severity measures impact.

- **S1 Critical** Product-wide outage, material data loss, or confirmed exposure across tenant boundaries.
- **S2 Major** Core workflow fails for affected users with no workable alternative.
- **S3 Moderate** Functionality is impaired and a practical workaround is available.
- **S4 Minor** Cosmetic or low-impact usability issue.

Priority measures urgency.

- **P1 Immediate** Triage immediately and resolve or explicitly disposition before release.
- **P2 High** Schedule in the current release or iteration.
- **P3 Normal** Schedule through regular backlog review.
- **P4 Low** Defer pending capacity or impact review.

Suggested workflow is New → Triaged → In progress → Ready for retest → Closed. Reopen if verification fails. Record the retest build, date, observed result, and evidence link.
