# Tenant isolation

See the [traceability matrix](../../docs/requirements-traceability.md) for source references. Use approved synthetic fixtures only. Cases that change state require approval and disposable test data.

## TC-SEC-001 · Verify isolation for separate tenant memberships

| Field | Value |
| --- | --- |
| Test case ID | TC-SEC-001 |
| Requirement ID | REQ-SEC-001 |
| Module | Tenant isolation |
| Objective | Verify isolation for separate tenant memberships |
| Preconditions | Two approved accounts with disjoint tenant memberships and separately seeded projects |
| Test data | Tenant A and B with distinct fixture labels |
| Priority | P1 |
| Test type | Cross-tenant / manual UI |
| Expected result | Each account sees its own tenant and projects only. The other tenant's fixture labels never appear. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Open the organization list as the Tenant A account.
2. Inspect projects in its selected organization.
3. Repeat in a separate browser session as the Tenant B account.

## TC-SEC-002 · Deny the approved foreign workspace link

| Field | Value |
| --- | --- |
| Test case ID | TC-SEC-002 |
| Requirement ID | REQ-SEC-001 |
| Module | Tenant isolation |
| Objective | Verify that switching sessions does not retain access to another tenant |
| Preconditions | Approved fixture users with disjoint memberships. A normal shareable workspace link can be copied in Tenant B. |
| Test data | Tenant A session and a Tenant B fixture workspace link |
| Priority | P1 |
| Test type | Cross-tenant permission / manual browser |
| Expected result | Tenant B data is absent. The app either denies access or returns the user to a workspace that their session may access. |
| Actual result | — |
| Execution status | NOT RUN |
| Evidence reference | — |
| Defect ID | — |

### Execution steps

1. Copy the normal Tenant B workspace link while signed in as Member B.
2. In a separate browser profile signed in as Member A1, open that approved fixture link.
3. Inspect the current workspace and visible content.
