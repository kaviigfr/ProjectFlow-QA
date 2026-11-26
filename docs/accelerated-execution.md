# Accelerated QA execution

Human results remain in the [manual suite](../manual-testing/test-cases/README.md). Automated results are reported separately. A passing automated subset does not establish that the complete case passed.

## Review of the 25 remaining manual cases

| Primary lane | Cases | Execution boundary |
| --- | --- | --- |
| Browser automation, read-only | TC-ROLE-001, TC-MYT-001, TC-ACT-001, TC-SEC-001, TC-SEC-002, TC-UI-002 | Use isolated synthetic sessions. Theme changes stay in the disposable browser context. The cross-tenant link case depends on a real workspace link obtained from the fixture UI. |
| Browser automation, writes pending | TC-ORG-001, TC-PRJ-001, TC-TASK-001, TC-TASK-002, TC-SPR-001, TC-SPR-003, TC-COL-001, TC-DM-001, TC-CHN-001, TC-NOT-001 | Inspect approved fixtures first where useful. The full cases require the write scope below. Joining a channel, submitting a chat message, or marking a notification read is a write. |
| API automation, writes pending | TC-AUTH-002, TC-ORG-002, TC-INV-002, TC-PRJ-002, TC-TASK-003, TC-SPR-002 | Execute validation and boundary requests only after approval. A rejected request under the contract may create state if the behavior regresses. |
| Human judgment | TC-UI-001 | Automate viewport widths, basic reachability, and horizontal overflow. A tester assesses usability, layout, and keyboard behavior. |
| Blocked by fixture prerequisites | TC-ROLE-002, TC-INV-001 | The sole-owner case requires an explicitly approved disposable organization so a regression cannot strand a baseline tenant. Invitation acceptance requires a fresh confirmed synthetic recipient and development link. Application invitation email delivery remains BLOCKED. |

## One approval for the pending write batch

Proposed disposable namespace is `pfqa-202611270002`, subject to a pre-write collision check. The baseline fixture data stays intact. The following is one approval scope covering setup and test actions.

| Area | Requested write scope |
| --- | --- |
| Identity and invitations | Create and confirm one new local profile-probe account via Mailpit. Provision its app profile once and attempt one repeat with a different synthetic name. Issue and accept four development-link invitations in the disposable working organization for the profile probe as MEMBER, Member A1 as MEMBER, Member A2 as MEMBER, and Admin A as ADMIN. Issue one pending MEMBER invitation to a different unused synthetic address, then attempt one duplicate. No application invitation email. |
| Organizations and roles | Owner A creates two disposable organizations, one working tenant and one sole-owner probe. Attempt one duplicate slug on the working tenant and one demotion of the sole OWNER to MEMBER on the separate probe tenant. Stop if either unexpectedly succeeds. |
| Projects | In the disposable working tenant, create and rename one functional project, then submit one create at 150 characters and one at 151. The valid boundary project supplies a separate sprint workspace if needed. |
| Tasks | In the functional project, create one default task, assign it to Member A1, and perform one assigned-member status change. Submit one creation each at 150 characters, 151 characters, and blank. Create two dedicated sprint tasks with DONE and IN_PROGRESS states and assign the unfinished one to Member A1. Use one existing disposable task to apply 21 points and attempt 22. |
| Sprints | Create two planned sprints in the functional project. Start the first and attempt to start the second once. Associate both dedicated sprint tasks with the active sprint and complete it once, sending unfinished work to backlog. |
| Collaboration and notification | Member A1 posts and edits one synthetic comment, with Member A2 inspecting controls. Create one disposable DM for Owner A and Member A1 and send one synthetic message. Admin A inspects the conversation list. Create one public channel and one private channel as Owner A, enroll Admin A in the private channel, and have Member A2 join the public channel once. Use the dedicated task assignment to verify one notification and perform one read acknowledgement. Allow read acknowledgements on the disposable DM only if produced automatically by opening it. |

Preserve all resulting records for inspection. The batch excludes resets, deletion, changes to baseline fixture records, service changes, external mail, and hosted services. Authorization includes the new account session and the named existing fixture sessions for these tests only. Stop any case before an action that would exceed the listed scope. This exact scope was approved for Batch 2. The approved mutations were run once and the namespace is reserved for inspection. See the [Batch 2 evidence](../reports/test-results/accelerated-batch-2.md).

## Human batch

- **Member A1, Tenant A** Run TC-UI-001 at 375 px and 1440 px using a separately authorized human fixture session. The automated session approval does not authorize human sign-in. Check that content remains usable and navigation works with keyboard and touch-size viewport controls. Capture one sanitized image per viewport and record the browser version and time.
- Preserve focused human follow-up for any automated discrepancy or accessibility issue. Use the matching account, tenant, and evidence instructions in the [case guide](test-execution-guide.md). Wait for approval before testing any persistent change.
