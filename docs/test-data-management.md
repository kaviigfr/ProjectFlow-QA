# Test data management

The [fixture manifest](../fixtures/manifest.json) defines six synthetic local Auth identities, two segregated organizations, three projects, twelve tasks, three sprints, and representative DM and channel scenarios. Tenant A contains Owner A, Admin A, Member A1, and Member A2. Tenant B contains Owner B and Member B.

## Namespace and identity

Generate a fresh `pfqa-<12 lowercase hex characters>` namespace. Every organization slug, fixture display label, task title, project, and sprint uses this namespace. Register the six addresses from the manifest under the reserved `example.test` domain using the isolated sign-up flow with unique passwords managed outside this repository. Confirm registration using local Mailpit. If a proposed address already exists, stop and allocate a new namespace. Preserve existing accounts.

An OWNER creates the tenant through the normal API and invites the named ADMIN or MEMBER through the application. Each recipient accepts with their own confirmed local identity. Application invitation delivery is configured for development links. Mailpit serves the Auth registration and confirmation flow. The operator must verify each invite destination and keep links and tokens private.

## Repeatability and recovery

Follow the [fixture runner instructions](../fixtures/README.md). The runner checks for conflicting labels, existing unrelated memberships, exact fixture roles, and changes to journaled IDs or baseline values. The journal contains UUIDs, an operation marker, and no passwords or tokens. It belongs to a single isolated instance and namespace.

After an ambiguous create, use the authorized owner view to compare the exact pending label, scope, and created record with the intended fixture. Have the operator reconcile the ignored journal only after confirming ownership and the correct ID. If ownership cannot be established, leave the old namespace intact and request approval for another namespace. Do not delete records or reset the database. Run one operator per namespace, and keep manual test writes separate from baseline verification.

## Approval scope

Authorize a specific namespace and the four verified isolated endpoints before any writes. Approval must explicitly cover creating and confirming six new local Auth accounts, creating six application profiles and two organizations, sending and accepting four local development invitations, creating three projects, twelve tasks and three sprints, applying task planning and sprint transitions, and creating fixture conversations, channel memberships, and synthetic messages. Approve subsequent manual test writes separately or enumerate them in the same approval. Confirm local-only delivery and no outbound mail.

Fixture changes require a name, owner, reason, and review date. Share evidence using fixture aliases and redact UUIDs where they are unnecessary, credentials, session data, and invitation links.
