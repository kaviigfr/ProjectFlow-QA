# Accelerated QA Batch 2

**Scope** Isolated staged ProjectFlow runtime and the approved disposable namespace pfqa-202611270002. The original namespace pfqa-202611270001 was retained.

## Approved disposable API execution

Twenty stage checks passed, including the Auth setup check and nineteen case-linked checks. The runner made the approved mutations once. It verified expected state after successful writes and expected HTTP rejections. Private run state remains Git-ignored. The write batch was not replayed.

| Case or stage | Result | Actual |
| --- | --- | --- |
| SETUP-AUTH | PASS | One new local account confirmed from Mailpit; Auth and backend identity returned HTTP 200. |
| TC-AUTH-002 | PASS | Repeat create returned original profile; GET preserved first name and subject. |
| TC-ORG-001 | PASS | Two approved disposable organizations created, with Owner A as OWNER. |
| TC-ORG-002 | PASS | Duplicate slug returned HTTP 409 SLUG_ALREADY_EXISTS. |
| TC-ROLE-002 | PASS | Sole-owner demotion returned HTTP 409 LAST_OWNER; OWNER retained. |
| TC-INV-001 | PASS | Four development invitations returned 201 and recipient acceptances returned 200 with correct roles. |
| TC-SEC-002-subset | PASS | Tenant B Member received HTTP 404 for the disposable working organization. |
| TC-INV-002 | PASS | One pending invitation created; duplicate returned HTTP 409 INVITATION_PENDING. |
| TC-PRJ-001 | PASS | Project create, rename and Member A1 readback matched. |
| TC-PRJ-002 | PASS | 150-character project accepted (201); 151-character project rejected (400). |
| TC-TASK-001 | PASS | Task defaults were BACKLOG/MEDIUM and Member A1 assignment persisted. |
| TC-TASK-002 | PASS | Assigned Member A1 changed status to IN_REVIEW and owner readback matched. |
| TC-TASK-003 | PASS | 150-character title accepted (201); 151-character and blank titles rejected (400). |
| TC-SPR-001 | PASS | First sprint ACTIVE; second start returned HTTP 409 and stayed PLANNED. |
| TC-SPR-002 | PASS | 21 accepted; 22 returned HTTP 400; 21 remained on readback. |
| TC-SPR-003 | PASS | COMPLETED sprint kept DONE task; IN_PROGRESS task moved to backlog with assignment preserved. |
| TC-COL-001-subset | PASS | Member A2 read Member A1’s comment and then observed the author’s persisted edit. |
| TC-DM-001 | PASS | Member A1 could read the persisted DM; the nonparticipant Admin A list omitted it. |
| TC-CHN-001 | PASS | Public discover/join and private hiding verified with exact membership readback. |
| TC-NOT-001 | PASS | Task assignment notification read persisted and unread count decreased by one. |

### Expected versus actual disposable counts

| Resource | Expected | Actual |
| --- | ---: | ---: |
| Confirmed Auth/profile pairs | 1 | 1 |
| Organizations / memberships | 2 / 6 | 2 / 6 |
| Invitations (accepted / pending) | 4 / 1 | 4 / 1 |
| Projects / tasks / sprints | 2 / 4 / 2 | 2 / 4 / 2 |
| Comments / conversations / messages | 1 / 3 / 1 | 1 / 3 / 1 |

## Playwright browser and authenticated GET regression

Final run started 2026-11-27 01:44:46 +0530 (Asia/Colombo). Local Chrome 158.0.8127.88. The ten original regression checks and five disposable browser checks passed. The browser verified postconditions after the approved API mutations.

| Automated ID | Case mapping | Result | Observed | Private evidence basename |
| --- | --- | --- | --- | --- |
| AUT-ROLE-001 | TC-ROLE-001 | PASS | Tenant A shows ADMIN, Member A1 is visible as MEMBER, and their row has no Change role control. | AUT-ROLE-001.png, AUT-ROLE-001.zip |
| AUT-MYT-001 | TC-MYT-001 | PASS | My Tasks shows assigned work across both Tenant A projects, excludes Member A2’s task, and filters to A1. | AUT-MYT-001.png, AUT-MYT-001.zip |
| AUT-ACT-001 | TC-ACT-001 | PASS | Workspace Activity shows fixture events and actor attribution. Selecting task creation returns task-created events. | AUT-ACT-001.png, AUT-ACT-001.zip |
| AUT-UI-002 | TC-UI-002 | PASS | Light and Dark selections survive reload; System follows dark and light device emulation. | AUT-UI-002.png, AUT-UI-002.zip |
| AUT-UI-001-LAYOUT | TC-UI-001 subset | PASS | Overview remains accessible at 375 and 1440 CSS px without document-wide horizontal overflow. | AUT-UI-001-LAYOUT.png, AUT-UI-001-LAYOUT.zip |
| AUT-SEC-002 | TC-SEC-002 | PASS | Opening Tenant B’s fixture project link from Tenant A does not render Tenant B project data. | AUT-SEC-002.png, AUT-SEC-002.zip |
| AUT-SEC-001-member-a1 | TC-SEC-001 subset | PASS | Workspace listings contain only the approved memberships and the baseline project list is unchanged. | results.json |
| AUT-SEC-001-member-b | TC-SEC-001 subset | PASS | Workspace listings contain only the approved memberships and the baseline project list is unchanged. | results.json |
| AUT-DM-READ | TC-DM-001 subset | PASS | Existing Owner A DM has three persisted fixture messages and Admin A’s DM is absent. | results.json |
| AUT-CHN-DISCOVERY | TC-CHN-001 subset | PASS | Member A2 can discover the public channel and the private channel is absent, without joining. | results.json |
| AUT-B2-ORG-001 | TC-ORG-001 result | PASS | Both disposable organizations are available to Owner A and show the OWNER role. | AUT-B2-ORG-001.png, AUT-B2-ORG-001.zip |
| AUT-B2-PRJ-001 | TC-PRJ-001 result | PASS | Member A1 sees the renamed disposable project and no project-creation action. | AUT-B2-PRJ-001.png, AUT-B2-PRJ-001.zip |
| AUT-B2-TASK-002 | TC-TASK-001 and TC-TASK-002 result | PASS | My Tasks shows the assigned disposable task with the saved In Review status. | AUT-B2-TASK-002.png, AUT-B2-TASK-002.zip |
| AUT-B2-COL-001 | TC-COL-001 permission subset | PASS | Member A2 reads the edited comment, and its row offers no Edit or Delete controls. | AUT-B2-COL-001.png, AUT-B2-COL-001.zip |
| AUT-B2-SPR-003 | TC-SPR-001 and TC-SPR-003 result | PASS | The first disposable sprint is shown as COMPLETED and the second as PLANNED. | AUT-B2-SPR-003.png, AUT-B2-SPR-003.zip |

The initial Batch 2 browser run had 12 PASS and 3 FAIL. The organization locator matched a hidden option, the task status locator did not resolve, and the sprint detail wait timed out. Revised locators selected the workspace header, the matching task row, and the selected sprint detail. All three assertions passed in the final rerun. Both runs' private traces and screenshots were retained under fixtures/.local/playwright. No product defect was confirmed.

## Newman regression

Final run started 2026-11-27 01:43:27 +0530 (Asia/Colombo). All 14 requests and 27 assertions passed. The only POST was a local fixture session grant. The sanitized JSON in fixtures/.local/newman omits sensitive request and response data.

| Request | Observed HTTP | Assertions | Status |
| --- | ---: | ---: | --- |
| Anonymous identity rejection | 401 | 1 | PASS |
| Local Member A1 authentication | 200 | 2 | PASS |
| Authenticated identity | 200 | 2 | PASS |
| Selected workspace membership | 200 | 2 | PASS |
| Manager-only invitation list rejection | 403 | 2 | PASS |
| Other tenant organization is hidden | 404 | 2 | PASS |
| Project collection shape | 200 | 2 | PASS |
| Project task collection | 200 | 2 | PASS |
| Task details and assignment | 200 | 2 | PASS |
| Sprint details | 200 | 2 | PASS |
| Task comments page | 200 | 2 | PASS |
| Member direct conversation | 200 | 2 | PASS |
| Persisted direct messages | 200 | 2 | PASS |
| Notification count shape | 200 | 2 | PASS |

## Preservation and limitations

Read-only database snapshots matched before and after the write batch and again after the final regression. The scope covered two original organizations, their six memberships, four invitations, three projects, twelve tasks, three sprints, associated sprint history and task activity, comments, notifications, four conversations, chat participants, twelve messages, and the six confirmed identity/profile mappings. Session metadata was outside the preservation fingerprint. Authorized memberships added only to the disposable working organization were asserted explicitly in Playwright.

Application invitation email delivery remains BLOCKED. Mailpit confirmed registration of the new local account. No human case was executed in this batch. TC-UI-001 still needs human responsive usability and keyboard testing. The [traceability matrix](../../docs/requirements-traceability.md) separates full, partial, and human coverage.
