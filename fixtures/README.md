# Isolated ProjectFlow fixtures

The [manifest](manifest.json) defines two synthetic tenants with disjoint roles, projects, tasks, sprints, and messaging scenarios. The [fixture management plan](../docs/test-data-management.md) describes enrollment and approval.

## Preview offline

```sh
python3 fixtures/provision.py plan pfqa-000000000000
```

The all-zero namespace above is an example. Generate and reserve a fresh namespace for a real run. The script uses Python 3 and a POSIX terminal. It accepts no credentials as command-line arguments.

## Apply or verify after approval

1. Recheck the [environment verification](../reports/test-results/environment-verification.md) against the active listeners. Confirm the exact namespace and local write scope in the approved run record.
2. Register and confirm only the six approved synthetic accounts through the isolated ProjectFlow sign-up and local Mailpit flow. Use the expected fixture names and collect each subject UUID and legitimate local session through the approved local identity workflow. Keep tokens in memory and supply them at the hidden prompt. Confirm every account belongs to this namespace before applying.
3. Run the command below with the approved namespace. It creates missing profiles and organizations through the application API. On a first run it stops before project data if invitation memberships are incomplete. Send and accept the approved invitations through the app using the development links. Rerun with the same namespace and journal to complete project, task, and sprint data.
4. Verify the baseline using the same namespace and sessions. After verification, prepare messaging through the normal UI using the manifest scenarios. Reuse an exact matching conversation or channel only when its participants and visibility match. Record setup once in the run log before posting synthetic messages.

```sh
python3 fixtures/provision.py apply <approved-namespace> --approval APPROVE-ISOLATED-QA-FIXTURES
python3 fixtures/provision.py verify <approved-namespace>
```

The approval argument is a deliberate execution gate. Obtain real approval before using it. The API runner pins loopback destinations, rejects redirects, checks runtime health and Auth key availability, and matches session issuer, email, and backend-verified subject. The ignored journal locks each namespace and tracks created IDs. If a create is unresolved, preserve the journal and stop for operator reconciliation. Use verify before functional testing because manual cases may change the baseline.
