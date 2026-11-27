# Human test execution sequence

**Status** All 27 cases are NOT RUN. Phase 4C provisioned and verified the baseline. Human test execution and additional writes identified below require separate approval. Before fixture-dependent cases, repeat the [isolated environment preflight](test-environment.md) and confirm that the [staged QA runtime baseline](qa-runtime-baseline.md) and the provisioned fixture records still match the planned run.

Use the namespace `pfqa-202611270001` for the baseline only. Open the isolated frontend at `http://localhost:53000/login` and use the synthetic credentials from the ignored local fixture store under `fixtures/.local/`. Restrict access to authorized testers and keep credentials out of evidence. For example, the Owner A address follows the manifest pattern with identity alias `owner-a`. Labels A1, A2, and B1 refer to the manifest project keys. Use a distinct browser profile for each actor. For manual API cases, the human tester signs in through the local browser, submits each request to the isolated backend using an approved local client and the cited API contract, and inspects each response. Keep session material out of screenshots and exports.

Run in the order below to preserve the baseline for initial observations. For additional fixture writes, obtain separate approval and reserve distinct synthetic records. Record tester, timestamp, build, browser or API client, case ID, expected and actual behavior, and sanitized evidence. Use PASS for a matched observation, FAIL for a verified mismatch, BLOCKED for an attempted case that cannot proceed, and NOT RUN for untouched cases. Link reproducible mismatches to the [defect template](../manual-testing/bug-reports/bug-report-template.md).

## 1. TC-AUTH-001 · Inspect the public sign-in page

**Account and organization** Signed out. Organization selection is None.

**Prerequisites and data** Fresh browser profile without a session. Case data is specified in the [case record](../manual-testing/test-cases/auth.md#tc-auth-001--inspect-the-public-sign-in-page).

**Approval required** No application write.

1. Open /login without entering credentials.
2. Inspect the heading and sign-in controls.

**Expected** The ProjectFlow sign-in page displays email and password fields and a sign-in action.

**Evidence** Screenshot of sign-in controls and browser/version.

## 2. TC-AUTH-003 · Reject an incorrect password and allow valid sign-in

**Account and organization** Owner A. Organization selection is A after successful sign-in.

**Prerequisites and data** Confirmed local fixture identity and a fresh browser profile. Case data is specified in the [case record](../manual-testing/test-cases/auth.md#tc-auth-003--reject-an-incorrect-password-and-allow-valid-sign-in).

**Approval required** Failed and successful sign-in attempts plus local session creation.

1. Open the isolated sign-in page.
2. Submit the fixture address with one incorrect password.
3. Check the rendered error and current location.
4. Submit the approved password.

**Expected** The incorrect password produces an error and leaves the session signed out. The valid password opens the authenticated workspace.

**Evidence** Sanitized error and workspace screenshots.

## 3. TC-ROLE-001 · Check member administration as ADMIN

**Account and organization** Admin A. Organization selection is A.

**Prerequisites and data** Member A1 exists in the directory. Case data is specified in the [case record](../manual-testing/test-cases/role.md#tc-role-001--check-member-administration-as-admin).

**Approval required** Session authorization only.

1. Open the team directory as ADMIN.
2. Inspect available actions for the existing MEMBER.

**Expected** The directory is visible and the role-change control is unavailable to the ADMIN.

**Evidence** Screenshot of the Admin A member menu.

## 4. TC-SEC-001 · Verify isolation for separate tenant memberships

**Account and organization** Member A1 then Member B. Organization selection is A then B.

**Prerequisites and data** Separate browser profiles with disjoint memberships and distinct project fixtures. Case data is specified in the [case record](../manual-testing/test-cases/sec.md#tc-sec-001--verify-isolation-for-separate-tenant-memberships).

**Approval required** Session authorization only.

1. Open the organization list as the Tenant A account.
2. Inspect projects in its selected organization.
3. Repeat in a separate browser session as the Tenant B account.

**Expected** Each account sees its own tenant and projects only. The other tenant's fixture labels never appear.

**Evidence** Two scoped workspace screenshots using aliases.

## 5. TC-SEC-002 · Deny the approved foreign workspace link

**Account and organization** Member B then Member A1. Organization selection is B then A.

**Prerequisites and data** Approved normal shareable link to a Tenant B fixture and two separate sessions. Mark blocked if no supported workspace link exists.. Case data is specified in the [case record](../manual-testing/test-cases/sec.md#tc-sec-002--deny-the-approved-foreign-workspace-link).

**Approval required** Session authorization only.

1. Copy the normal Tenant B workspace link while signed in as Member B.
2. In a separate browser profile signed in as Member A1, open that approved fixture link.
3. Inspect the current workspace and visible content.

**Expected** Tenant B data is absent. The app either denies access or returns the user to a workspace that their session may access.

**Evidence** Sanitized browser path and denial or scoped redirect screenshot.

## 6. TC-MYT-001 · Verify project grouping and assignee scope

**Account and organization** Member A1. Organization selection is A.

**Prerequisites and data** Tasks A1-T1 and A2-T1 assigned to Member A1. A1-T2 belongs to Member A2.. Case data is specified in the [case record](../manual-testing/test-cases/myt.md#tc-myt-001--verify-project-grouping-and-assignee-scope).

**Approval required** Session authorization only.

1. Open My Tasks in the fixture organization.
2. Inspect both project groups.
3. Apply the first project's filter.

**Expected** The two assigned tasks appear under their projects. The other user's task is absent. The filter returns only the first project's assigned item.

**Evidence** Grouping screenshot before and after the A1 filter.

## 7. TC-ACT-001 · Filter the organization activity feed

**Account and organization** Owner A. Organization selection is A.

**Prerequisites and data** The activity feed contains known project and task events with synthetic actors. Case data is specified in the [case record](../manual-testing/test-cases/act.md#tc-act-001--filter-the-organization-activity-feed).

**Approval required** Session authorization only.

1. Open workspace Activity.
2. Confirm fixture entries and actor labels.
3. Select an available activity type filter.

**Expected** Entries match the selected type and display the corresponding actor or supported fallback.

**Evidence** Screenshots of unfiltered and filtered activity showing fixture aliases.

## 8. TC-UI-001 · Check workspace layout at mobile and desktop widths

**Account and organization** Member A1. Organization selection is A.

**Prerequisites and data** Use browser responsive mode at 375 px and 1440 px. Case data is specified in the [case record](../manual-testing/test-cases/ui.md#tc-ui-001--check-workspace-layout-at-mobile-and-desktop-widths).

**Approval required** Session authorization only.

1. Open the workspace at 375 px.
2. Inspect navigation and primary content.
3. Repeat at 1440 px.

**Expected** Primary content remains usable and navigation accessible at both widths without page-level horizontal overflow.

**Evidence** Both viewport screenshots with widths recorded.

## 9. TC-UI-002 · Check theme selection and persistence

**Account and organization** Member A1. Organization selection is A.

**Prerequisites and data** Browser storage enabled and dark OS emulation available. Case data is specified in the [case record](../manual-testing/test-cases/ui.md#tc-ui-002--check-theme-selection-and-persistence).

**Approval required** Browser-local theme preference and session authorization.

1. Select Light and reload.
2. Select Dark and reload.
3. Select System and emulate a dark OS preference.

**Expected** Explicit choices persist and System follows the emulated preference.

**Evidence** Screenshots at each appearance and reload.

## 10. TC-ROLE-002 · Preserve the sole owner

**Account and organization** Owner A. Organization selection is A.

**Prerequisites and data** Tenant A has exactly one OWNER. Case data is specified in the [case record](../manual-testing/test-cases/role.md#tc-role-002--preserve-the-sole-owner).

**Approval required** Any attempted role change or removal requires approval even if expected to fail.

1. Sign in as the sole OWNER.
2. Inspect the role-change or removal options for that owner.
3. If the page offers the action, attempt to change the role to MEMBER and reload.

**Expected** The UI prevents the change or reports a rejection. The organization still has one OWNER.

**Evidence** Role action availability or sanitized rejection, plus unchanged owner count.

## 11. TC-AUTH-002 · Verify idempotent profile provisioning

**Account and organization** New Profile Probe identity. Organization selection is None.

**Prerequisites and data** Separately approved confirmed local Auth account with no application profile. Use two synthetic names.. Case data is specified in the [case record](../manual-testing/test-cases/auth.md#tc-auth-002--verify-idempotent-profile-provisioning).

**Approval required** New Auth identity and profile provisioning.

1. Provision the profile using the first name.
2. Repeat provisioning using the second name.
3. Read the profile using the same identity.

**Expected** The original profile is returned and the stored name remains the first name.

**Evidence** Status and name alias from first, repeated, and read requests.

## 12. TC-ORG-001 · Create and find a synthetic organization

**Account and organization** Owner A. Organization selection is New separate test organization.

**Prerequisites and data** Reserve an additional organization name and slug outside the baseline. Case data is specified in the [case record](../manual-testing/test-cases/org.md#tc-org-001--create-and-find-a-synthetic-organization).

**Approval required** New organization and membership write.

1. Create the organization from the workspace.
2. Return to the organization list and reopen the organization.

**Expected** The organization appears and the creator is identified as OWNER.

**Evidence** Created organization and OWNER role screenshots.

## 13. TC-ORG-002 · Check a duplicate organization slug

**Account and organization** Owner A. Organization selection is A for the duplicate slug.

**Prerequisites and data** Exact existing Tenant A slug and separately approved request. Case data is specified in the [case record](../manual-testing/test-cases/org.md#tc-org-002--check-a-duplicate-organization-slug).

**Approval required** Duplicate create attempt and permission to retain any unexpected new record for triage.

1. Submit an organization create request using the fixture slug.
2. Refresh the organization list.

**Expected** The API returns 409 SLUG_ALREADY_EXISTS and no second organization is listed.

**Evidence** HTTP 409 code and unchanged list.

## 14. TC-INV-001 · Accept a MEMBER invitation

**Account and organization** Owner A and New Invite Probe identity. Organization selection is A.

**Prerequisites and data** Separately approved confirmed recipient not in A. Use the approved local development link. Record application invitation email as NOT RUN in this execution.. Case data is specified in the [case record](../manual-testing/test-cases/inv.md#tc-inv-001--accept-a-member-invitation).

**Approval required** Additional recipient, invitation send and acceptance, and membership.

1. Send a MEMBER invitation.
2. Open the locally captured link as the matching recipient.
3. Open the organization and inspect membership.

**Expected** The recipient gains MEMBER access to the target organization.

**Evidence** Sanitized invitation acceptance and role observations with link omitted. Record Mailpit account confirmation evidence separately when applicable.

## 15. TC-INV-002 · Check a duplicate pending invitation

**Account and organization** Owner A. Organization selection is A.

**Prerequisites and data** Separately approved pending invite for a fresh synthetic recipient. Case data is specified in the [case record](../manual-testing/test-cases/inv.md#tc-inv-002--check-a-duplicate-pending-invitation).

**Approval required** Additional pending invitation and duplicate send attempt.

1. Submit the same invitation again.
2. Inspect the tenant invitation list.

**Expected** The API returns 409 INVITATION_PENDING and the address still has one pending invitation.

**Evidence** HTTP 409 code and one matching pending invite.

## 16. TC-PRJ-001 · Create and edit a project

**Account and organization** Owner A then Member A1. Organization selection is A.

**Prerequisites and data** Reserve a new project name and replacement name. Case data is specified in the [case record](../manual-testing/test-cases/prj.md#tc-prj-001--create-and-edit-a-project).

**Approval required** New project and rename.

1. Create a project as OWNER.
2. Rename it as OWNER.
3. Open the project list as MEMBER.

**Expected** The updated name appears to the MEMBER.

**Evidence** Manager confirmation and member view screenshots.

## 17. TC-PRJ-002 · Compare project name lengths of 150 and 151

**Account and organization** Owner A. Organization selection is A.

**Prerequisites and data** Generate two distinct ASCII names of 150 and 151 characters. Case data is specified in the [case record](../manual-testing/test-cases/prj.md#tc-prj-002--compare-project-name-lengths-of-150-and-151).

**Approval required** Valid project create and invalid create attempt.

1. Submit the 150-character project name.
2. Submit the 151-character project name.
3. Inspect the project list.

**Expected** The first request creates a project and the second returns 400 INVALID_INPUT.

**Evidence** Lengths, HTTP statuses and sanitized validation code.

## 18. TC-TASK-001 · Create and assign a task

**Account and organization** Owner A. Organization selection is A, project A1.

**Prerequisites and data** Use a dedicated new task and Member A1 as assignee. Case data is specified in the [case record](../manual-testing/test-cases/task.md#tc-task-001--create-and-assign-a-task).

**Approval required** Create task and assign Member A1.

1. Create a task with only a title using the available defaults.
2. Open its details.
3. Assign the fixture member and reload.

**Expected** Initial status is Backlog and priority is Medium. The saved assignee is shown after refresh.

**Evidence** Default state and saved assignee screenshots.

## 19. TC-TASK-002 · Check assigned MEMBER edit controls

**Account and organization** Member A1. Organization selection is A, project A1.

**Prerequisites and data** Use the dedicated assigned task from TC-TASK-001. Case data is specified in the [case record](../manual-testing/test-cases/task.md#tc-task-002--check-assigned-member-edit-controls).

**Approval required** Task status change.

1. Open the assigned task as MEMBER.
2. Inspect edit capabilities.
3. Move the task to In Review and reload.

**Expected** Status change persists. Manager-only edits are unavailable.

**Evidence** Member controls and persisted In Review state.

## 20. TC-TASK-003 · Enforce task title validation

**Account and organization** Owner A. Organization selection is A, project A1.

**Prerequisites and data** Prepare distinct titles of 150, 151 and zero characters. Case data is specified in the [case record](../manual-testing/test-cases/task.md#tc-task-003--enforce-task-title-validation).

**Approval required** One valid create and two validation attempts.

1. Submit a title-only create with 150 letters.
2. Submit the same request shape with 151 letters.
3. Submit it again with a blank title.
4. Confirm only the valid task exists in the project.

**Expected** The valid case returns HTTP 201. The two invalid cases return HTTP 400 INVALID_INPUT.

**Evidence** Input lengths, HTTP statuses, and list result.

## 21. TC-SPR-001 · Check the one-active-sprint rule

**Account and organization** Owner A. Organization selection is A, project A2.

**Prerequisites and data** Prepare two planned sprints in A2 and ensure neither is active before execution. Case data is specified in the [case record](../manual-testing/test-cases/spr.md#tc-spr-001--check-the-one-active-sprint-rule).

**Approval required** Additional planned sprint if needed, start, and second start attempt.

1. Start the first sprint.
2. Attempt to start the second using the normal Sprint UI if offered.
3. Refresh the sprint list.

**Expected** The first sprint is active and the second remains planned. The UI prevents or reports the second start.

**Evidence** Sprint states before and after the second attempt.

## 22. TC-SPR-002 · Check allowed and unsupported estimates

**Account and organization** Owner A. Organization selection is A, project A1.

**Prerequisites and data** Use a separately approved disposable task with no estimate. Case data is specified in the [case record](../manual-testing/test-cases/spr.md#tc-spr-002--check-allowed-and-unsupported-estimates).

**Approval required** Estimate updates and rejected validation attempt.

1. Set the estimate to 21 using the task planning operation.
2. Submit 22 for the same task.
3. Read the task.

**Expected** 21 is accepted, 22 is rejected, and the persisted estimate remains 21.

**Evidence** 21/22 request outcomes and retained estimate.

## 23. TC-SPR-003 · Complete a sprint with unfinished work

**Account and organization** Owner A. Organization selection is A, project A1.

**Prerequisites and data** Use a dedicated active sprint with one DONE and one assigned unfinished task. Schedule around the active-sprint limit.. Case data is specified in the [case record](../manual-testing/test-cases/spr.md#tc-spr-003--complete-a-sprint-with-unfinished-work).

**Approval required** Dedicated sprint and task planning writes plus sprint completion and backlog transfer.

1. Open the active sprint.
2. Start completion and inspect the unfinished-work prompt.
3. Choose backlog and confirm.
4. Inspect sprint history and the backlog.

**Expected** The sprint is completed and the DONE task stays with it. The unfinished task moves to backlog with its status and assignee preserved.

**Evidence** Before/after task status and assignee, sprint history, and backlog.

## 24. TC-COL-001 · Check comment ownership controls

**Account and organization** Member A1 then Member A2 then Member A1. Organization selection is A, project A1.

**Prerequisites and data** Use a dedicated synthetic task and comment text. Case data is specified in the [case record](../manual-testing/test-cases/col.md#tc-col-001--check-comment-ownership-controls).

**Approval required** Comment creation and author edit.

1. Post a comment as the first member.
2. Open the task as the second member and inspect comment actions.
3. Return as the first member and edit the comment.

**Expected** Both can read the comment. Only the author sees edit/delete actions, and the edit persists.

**Evidence** Both member views and persisted edited text.

## 25. TC-DM-001 · Send a DM and check participant visibility

**Account and organization** Owner A then Member A1 then Admin A. Organization selection is A.

**Prerequisites and data** The Owner A and Member A1 DM exists. Admin A is outside that DM and participates in the separate DM with Member A2. Case data is specified in the [case record](../manual-testing/test-cases/dm.md#tc-dm-001--send-a-dm-and-check-participant-visibility).

**Approval required** Additional synthetic DM message and any read acknowledgement.

1. As Owner A, open the existing DM with Member A1 and send the approved test message.
2. Open the same DM as Member A1 and verify the message.
3. As Admin A, inspect the conversation list and confirm the target DM is absent. The separate DM with Member A2 may be present.

**Expected** Participants see the message. The nonparticipant ADMIN's conversation list omits that direct conversation.

**Evidence** Participant screenshots and Admin A conversation list.

## 26. TC-CHN-001 · Compare public and private channel discovery

**Account and organization** Member A2. Organization selection is A.

**Prerequisites and data** Public A is discoverable and private A excludes Member A2. Case data is specified in the [case record](../manual-testing/test-cases/chn.md#tc-chn-001--compare-public-and-private-channel-discovery).

**Approval required** Public channel join and any read acknowledgement.

1. Open the channel browser as the member.
2. Find and join the public fixture channel.
3. Inspect channel navigation for the private fixture channel.

**Expected** The public channel is discoverable and appears after joining. The private channel is absent.

**Evidence** Discovery view and joined channel navigation.

## 27. TC-NOT-001 · Read a task-assignment notification

**Account and organization** Owner A then Member A1. Organization selection is A, project A1.

**Prerequisites and data** Use a dedicated task and a quiet notification window. Case data is specified in the [case record](../manual-testing/test-cases/not.md#tc-not-001--read-a-task-assignment-notification).

**Approval required** Task assignment, notification creation, and read acknowledgement.

1. Assign the task as manager.
2. Open notifications as recipient and note unread state.
3. Mark the notification read and refresh.

**Expected** The assignment entry is visible to the recipient. Its read state persists and the unread count decreases by one when no other notifications arrive.

**Evidence** Unread count and persisted read state.

## Remaining human usability batch

**TC-UI-001 / REQ-UI-001** · Member A1 · Tenant A. One valid human sign-in and local session creation are approved. Use a fresh browser profile and stay in the isolated workspace. Stop if sign-in fails. No other persistent writes are in scope.

1. Open `http://localhost:53000/login`. Before signing in, Tab through the email field, password field and Sign in button. Check that each control has a label and visible focus. Retrieve the `member-a1` credentials privately from the ignored fixture store and submit once.
2. Select Tenant A. At **375 CSS px**, check that text and primary controls stay readable, with no clipping or horizontal page scrolling. Tab to the workspace menu, open it with Enter, navigate to Projects, and reopen it to check that Escape closes it and restores focus to the toggle.
3. At **1440 CSS px**, use the keyboard to open **My Tasks** from the sidebar. Confirm that focus is visible and Tab and Shift+Tab traverse the page in a sensible order. Inspect the Search and Project filter labels. Use the Project filter with the keyboard, verify the result updates, and clear it. Leave data unchanged.
4. Record any usability obstacle, form control without a usable label, focus loss, or keyboard trap. Note browser and version, execution time with time zone, and one sanitized screenshot filename per width. Report what happened instead of grading from the automated viewport checks alone.

The case remains **NOT RUN** pending human observations.
