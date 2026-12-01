# ProjectFlow v1.0.0-beta.1 compatibility

The system under test is the [public ProjectFlow application](https://github.com/kaviigfr/ProjectFlow).
The [official beta](https://github.com/kaviigfr/ProjectFlow/releases/tag/v1.0.0-beta.1)
points to `f677d948eb169794e6c91accf5d11a3b7dbbe0fb`. Its original source is
AGPL-3.0-only. The QA repository is independent.

The November 27 execution used a staged workspace whose comparison point was
`00a7c8c5fdad1f68b2c547f95aeee9eddd143d12`. The
[baseline review](qa-runtime-baseline.md) records staged differences and limits.
The baseline below is a source comparison point. The staged runtime included
some recovery changes beyond that revision.

| Area | Source review and beta regression |
| --- | --- |
| Authentication | Sign-in adds recovery display state and a conditional link. Spring JWT validation was unchanged across the compared source revisions. Retest ordinary sign-in, confirmation and session behavior when a fresh Auth fixture is available. |
| Password recovery | The beta adds recovery request, callback and update handlers, opt-in configuration, and a session-bound recovery grant. Official beta tests use provider/session fixtures for disabled, invalid, expired and successful branches. A genuine confirmation, reset email, elapsed provider expiry and credential rotation still need local Auth and Mailpit. |
| Display name | The beta adds a self-profile update in the frontend proxy, dashboard and backend. The QA contract suite checks blank, non-string, overlong and boundary-length names, plus alternate-account rejection. An official backend test confirms the update uses the authenticated subject. |
| Messaging and notifications | The compared source has a composer mention-state correction and icon attribution updates. The core backend chat and collaboration sources are byte-identical in the comparison. Official browser fixtures exercised messaging and notification interactions. Repeat live mention and unread/reconnect checks with two isolated sessions. |
| Authorization and activity | Replayed official role, collaboration, activity, analytics and sprint checks with synthetic database data. These exercise HTTP-style Spring MVC requests and mapped principals. Fresh browser sessions and nested chat routes remain a QA acceptance target. |
| Existing QA automation | Keep the loopback guards. The QA browser and API suites need a fresh fixture with the expected identities and roles. Existing historical Selenium, Newman and REST Assured results refer to the staged runtime and its separate disposable batches. |

## December 1 targeted execution

| Check | Pass | Fail | Skip | Evidence boundary |
| --- | ---: | ---: | ---: | --- |
| QA framework JUnit and Mockito | 9 | 0 | 0 | Database-free QA module |
| Independent QA display-name adapter contract | 3 | 0 | 0 | Exact beta source, injected session and fetch, no network requests |
| Official beta recovery, profile and messaging frontend suites | 36 | 0 | 0 | Node and Chromium fixtures, no Auth provider |
| Official beta targeted backend tests | 11 | 0 | 0 | Disposable PostgreSQL 18.3 and synthetic Auth table, including the separate ES256 self-profile fixture |

Other completed release checks include Playwright syntax and dependency
validation, static validation of all 14 Newman collection requests, Actionlint,
repository configuration checks, redacted secret scanning and report generation.
The Maven test run compiled Selenium and REST Assured test classes. The QA
Playwright, Selenium, Newman and REST Assured live suites were not run against
the official beta. Docker Desktop was unavailable. The investigation used no
existing QA fixtures or hosted services.

Run the independent profile adapter check on Node 22 or later with built-in
TypeScript stripping enabled. Point it at a trusted checkout of the verified
release revision.

```sh
PROJECTFLOW_SOURCE_DIR=/path/to/verified/ProjectFlow \
  node --test automation/contract/profile-update.test.mjs
```

## What the targeted backend run adds

- Direct ADMIN role changes to OWNER and ADMIN returned HTTP 403.
- Nonauthor comment deletion failed for owners and admins. Author deletion
  succeeded, retained a tombstone, and recorded a single deletion event.
- Priority and status changes and assignments contributed to the organization
  Activity Feed. Task-level sprint and estimate audit records were also checked.
  Dedicated organization-feed assertions for sprint editing and estimate changes
  are still pending.
- Analytics overview, sprint analytics and workload enforced nested tenant
  scope. Sprint routes and pagination authorization were also checked.
  The remaining *live QA* nested target is conversation-scoped chat operations.

The [requirements matrix](requirements-traceability.md) keeps the historical
QA inventory separate from this exact-beta evidence. No human cases were added.
