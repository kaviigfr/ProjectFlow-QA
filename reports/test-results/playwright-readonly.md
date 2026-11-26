# Isolated Playwright read-only batch

**Run** 2026-11-26T20-01-58-861Z. Started November 27, 2026 at 01:31:58 +05:30 (Asia/Colombo).

**Environment** Reviewed staged runtime on isolated ports 53000, 58080, 58000 and 58025. Fixture namespace pfqa-202611270001.

**Tooling** Local Chrome 158.0.8127.88 and Playwright 1.58.2.

| Automated ID | Manual mapping | Mode | Start (+05:30) | Result | Observed | Private evidence basename |
| --- | --- | --- | --- | --- | --- | --- |
| AUT-ROLE-001 | TC-ROLE-001 | browser | 01:32:00 | PASS | Tenant A shows ADMIN, Member A1 is visible as MEMBER, and their row has no Change role control. | AUT-ROLE-001.png, AUT-ROLE-001.zip |
| AUT-MYT-001 | TC-MYT-001 | browser | 01:32:04 | PASS | My Tasks shows assigned work across both Tenant A projects, excludes Member A2’s task, and filters to A1. | AUT-MYT-001.png, AUT-MYT-001.zip |
| AUT-ACT-001 | TC-ACT-001 | browser | 01:32:08 | PASS | Workspace Activity shows fixture events and actor attribution. Selecting task creation returns task-created events. | AUT-ACT-001.png, AUT-ACT-001.zip |
| AUT-UI-002 | TC-UI-002 | browser | 01:32:12 | PASS | Light and Dark selections survive reload; System follows dark and light device emulation. | AUT-UI-002.png, AUT-UI-002.zip |
| AUT-UI-001-LAYOUT | TC-UI-001 subset | browser | 01:32:16 | PASS | Overview remains accessible at 375 and 1440 CSS px without document-wide horizontal overflow. | AUT-UI-001-LAYOUT.png, AUT-UI-001-LAYOUT.zip |
| AUT-SEC-002 | TC-SEC-002 | browser | 01:32:19 | PASS | Opening Tenant B’s fixture project link from Tenant A does not render Tenant B project data. | AUT-SEC-002.png, AUT-SEC-002.zip |
| AUT-SEC-001-member-a1 | TC-SEC-001 subset | GET API | 01:32:24 | PASS | Workspace and project listings contain only the authenticated fixture tenant. | results.json |
| AUT-SEC-001-member-b | TC-SEC-001 subset | GET API | 01:32:24 | PASS | Workspace and project listings contain only the authenticated fixture tenant. | results.json |
| AUT-DM-READ | TC-DM-001 subset | GET API | 01:32:24 | PASS | Existing Owner A DM has three persisted fixture messages and Admin A’s DM is absent. | results.json |
| AUT-CHN-DISCOVERY | TC-CHN-001 subset | GET API | 01:32:25 | PASS | Member A2 can discover the public channel and the private channel is absent, without joining. | results.json |

Final batch totals were **10 PASS, 0 FAIL, 0 BLOCKED**. Six browser checks and four authenticated GET checks exercised nine distinct case mappings and eight of 24 cataloged requirements. Coverage includes read-only subsets.

The final run used five approved synthetic accounts, with at most one sign-in per context. Browser cases captured masked screenshots and private traces, plus separate 375 px and 1440 px captures. JSON results, traces and images are under the Git-ignored `fixtures/.local/playwright/2026-11-26T20-01-58-861Z/` directory. This summary contains sanitized findings.

An initial launch found no matching bundled browser. The completed run used the installed Chrome executable. Earlier My Tasks locator timeouts affected navigation and project filtering. Both passed after selector corrections. No product defect was confirmed.

No test submitted a fixture mutation. DM and channel checks used existing data. Application invitation email delivery remains BLOCKED, and human case statuses are unchanged by automation.
