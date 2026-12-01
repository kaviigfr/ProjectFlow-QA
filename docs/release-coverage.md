# Batch 5 coverage review

The prior catalog had six partial requirements. Batch 5 exercised three additional GET cases without fixture writes.

| Requirement | Added evidence or remaining gap |
| --- | --- |
| REQ-MYT-001 | **Full.** REST Assured followed a genuine URL-safe cursor and verified the two assigned fixture tasks in NAME_ASC order across both projects. Earlier runs covered the cataloged filters. |
| REQ-ACT-001 | **Partial.** A genuine cursor continued the project, type and actor filtered page, with four distinct events and no final continuation. Additional event families remain untested. |
| REQ-SEC-001 | **Partial.** Tenant B received 404 for existing Tenant A task comments, activity and notifications in addition to earlier route-family checks. Remaining nested families include independent role-scoped analytics and chat resource operations outside this run. |
| REQ-ROLE-001 | **Partial.** Owner promotion/restoration, last-owner protection and Admin UI control absence passed previously. A direct ADMIN role-change write remains outside approval. |
| REQ-COL-001 | **Partial.** Author create/edit and nonauthor read/edit behavior are covered. Author-only deletion is outside the preservation scope. |
| REQ-UI-001 | **Partial.** Automated layout and viewport checks passed. Human responsive usability, focus order and keyboard behavior remain pending. [Human batch](test-execution-guide.md#remaining-human-usability-batch) |

The three cases brought the REST Assured suite to 16 passing tests. The catalog remains 24 unique requirements, of which 19 have full cataloged evidence and five remain partial. [Traceability matrix](requirements-traceability.md)


## Batch 6 remaining behaviors

| Partial requirement | Verified in Batch 6 or exact remaining gap |
| --- | --- |
| REQ-ROLE-001 | Direct ADMIN request to change a member role has not been exercised. Prior Owner transition, last-owner protection and Admin UI restrictions passed. |
| REQ-COL-001 | Author-only deletion and retained deleted-comment behavior remain untested under the preservation boundary. Prior author edit and nonauthor edit rejection passed. |
| REQ-ACT-001 | A completed sprint event identified the expected project and actor. Other lifecycle and task-change event families, such as sprint edit and priority/estimate changes, remain untested in the feed. |
| REQ-UI-001 | Physical keyboard and usability observations at 375 and 1440 px remain pending. The human session includes visible focus, form labels and navigation. |
| REQ-SEC-001 | Analytics overview allowed the authorized fixture member and returned 404 to the other tenant. Additional nested routes, including workload and sprint analytics and other chat resources, remain untested. |

The catalog remains 19 full and five partial. Human evidence must come from the [focused usability batch](test-execution-guide.md#remaining-human-usability-batch).

## Official beta supplemental regression

The [exact-beta check results](official-beta-compatibility.md#what-the-targeted-backend-run-adds) add fixture evidence for direct ADMIN denial and author-only deletion. Organization-wide estimate and sprint-edit projections, nested live chat, and human usability remain open. The original 19 full and five partial mappings describe the historical QA suite.
