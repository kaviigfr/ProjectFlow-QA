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
4. Verify the baseline using the same namespace and sessions. After verification, provision messaging through the supported app API using the [exact manifest scope](../docs/test-data-management.md). Verify each listed membership before sending its three messages. Skip any UI action that initializes an extra default channel.

```sh
python3 fixtures/provision.py apply <approved-namespace> --approval APPROVE-ISOLATED-QA-FIXTURES
python3 fixtures/provision.py verify <approved-namespace>
```

The approval argument is a deliberate execution gate. Obtain real approval before using it. The API runner pins loopback destinations, rejects redirects, checks runtime health and Auth key availability, and matches session issuer, email, and backend-verified subject. The ignored journal locks each namespace and tracks created IDs. If a create is unresolved, preserve the journal and stop for operator reconciliation. Use verify before functional testing because manual cases may change the baseline.

Phase 4B stopped at the [runtime authentication gate](../reports/test-results/fixture-provisioning.md). Account confirmation still requires Mailpit. The four application invitations may use development links.

Phase 4C provisioned and verified namespace `pfqa-202611270001`. Use verification mode with authorized fixture sessions when rechecking the baseline. Running apply again is unnecessary. The [Phase 4C evidence](../reports/test-results/fixture-provisioning.md#phase-4c-provisioning--fix-20261127-03) records the actual counts and separate messaging checks.

Batch 2 reserves disposable namespace `pfqa-202611270002`. The approved application writes are scripted in [disposable-batch.py](disposable-batch.py). The script refuses to replay after creating a private run marker. Use `--preflight` before a proposed run and `--verify-baseline` after execution. The latter compares read-only snapshots of the original fixtures and checks actual disposable resource counts.

Batch 4 uses `pfqa-202611270003` under the [approved coverage scope](../docs/java-coverage-gaps.md#one-future-persistent-write-approval). The [single-use runner](coverage-batch.py) preserves both prior snapshots and rejects replay. Run `python3 fixtures/coverage-batch.py --verify-previous` for a read-only comparison after later tests.
