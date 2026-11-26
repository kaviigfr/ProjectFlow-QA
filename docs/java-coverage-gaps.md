# Batch 3 coverage review

The Java checks extend the Batch 2 evidence with combined My Tasks project and status filters, manager-only invitation activity, recipient-scoped notification read state, and nested cross-tenant project, task and sprint denials. Selenium also inspects the Admin project creation affordance. Existing cases reproduced in another framework retain the same requirement IDs.

| Batch 2 partial requirement | Batch 3 evidence or remaining variation |
| --- | --- |
| REQ-AUTH-001 | Selenium public and authenticated access plus REST Assured anonymous API denial exercise the cataloged behavior. The wrong-password browser result remains human evidence. |
| REQ-ROLE-001 | Selenium verified Admin member controls and REST Assured verified positive manager reads. An actual successful role change remains untested. |
| REQ-PRJ-001 / REQ-PRJ-002 | Admin action visibility and scoped readback are covered. Admin create/edit and required-name rejection remain untested. |
| REQ-TASK-002 | Existing valid Member status transition remains verified. Other field changes and unassigned Member writes still need a disposable write scope. |
| REQ-SPR-002 / REQ-SPR-003 | Batch 2 passed its estimate boundary and backlog disposition. Remaining allowed values, unset and missing disposition still need a write scope. |
| REQ-COL-001 | Comment response shape is checked. Nonauthor API edit rejection and deletion behavior remain untested. |
| REQ-NOT-001 | Read acknowledgement is visible only to the recipient. Mention-triggered delivery still needs a write scope. |
| REQ-MYT-001 | Combined project and status filtering checked. Search and other filters remain partial. |
| REQ-ACT-001 | OWNER invitation event filter passed, MEMBER filter rejected and MEMBER default feed hid invitation events. Additional event filters remain partial. |
| REQ-UI-001 | Prior automation covers representative viewport widths. Human usability and keyboard assessment remain pending. |
| REQ-SEC-001 | Nested organization/project/task/sprint and DM denials checked using only approved fixture data. Other object families remain partial. |

## One future persistent-write approval

No Batch 3 fixture writes were requested or executed. To run the remaining mutation-dependent variations in a later batch, approve one separate disposable namespace and the following exact scope.

1. Owner A creates one isolated organization and grants Admin A and Member A1 their respective roles through two development invitations and acceptances. Admin A creates and renames one project. Submit one additional create without a name.
2. In that project, create two synthetic tasks and assign one to Member A1. As Member A1, attempt one non-status update on the assigned task and one status update on the unassigned task. Expect rejection and verify readback.
3. As a manager, apply the seven supported story-point values and unset once on one disposable task. Create and start one sprint, add one unfinished task, and attempt completion without a disposition. Verify rejection and retained state.
4. As Member A1, post one synthetic comment mentioning Admin A and verify the recipient notification. As Admin A, attempt one nonauthor edit on that comment and verify rejection. Finally, as Owner A, promote Member A1 to ADMIN and restore MEMBER in the disposable organization only.

Preserve all records. Keep deletion, hosted services, external email, resets and baseline edits outside this scope. Comment deletion remains untested under the existing preservation rule. Stop if an unexpected acceptance would exceed an approved state change.


## Batch 4 disposition

The approved scope ran once in pfqa-202611270003. Admin project writes, missing names, task authorization, all estimates and unset, unfinished-work validation, mention delivery, nonauthor edits, and role promotion/restoration were observed. See the [Batch 4 evidence](../reports/test-results/accelerated-batch-4.md). Comment deletion and a direct ADMIN role-change attempt were outside the approved write list. Human responsive usability remains pending.
