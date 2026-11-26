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
