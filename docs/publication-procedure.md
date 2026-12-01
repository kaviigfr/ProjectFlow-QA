# ProjectFlow QA publication procedure

The original private checkout and its fixture data are preserved. The sanitized
release clone uses the confirmed GitHub noreply identity. The public destination
`kaviigfr/ProjectFlow-QA` existed and was empty when checked on December 1, 2026.

Complete the [publication clearance](publication-clearance.md) and approve the
exact final commit and push separately. If approval requires removing a
historical file, prepare a new sanitized clone and rescan its complete history.
Use the [official beta compatibility report](official-beta-compatibility.md)
for the application revision and current evidence.

With approval, run from the final sanitized QA candidate. Set
`QA_EXPECTED_SHA` to the exact cleared commit. If the destination has acquired
refs, stop and review them before any push.

```sh
set -eu
: "${QA_EXPECTED_SHA:?Set the exact approved QA commit}"
test "$(git rev-parse HEAD)" = "$QA_EXPECTED_SHA"
test "$(git branch --show-current)" = main
test -z "$(git status --porcelain)"
test "$(git remote get-url origin)" = https://github.com/kaviigfr/ProjectFlow-QA.git
test "$(git config user.email)" = 178264575+kaviigfr@users.noreply.github.com
test "$(gh api repos/kaviigfr/ProjectFlow-QA --jq '.full_name == "kaviigfr/ProjectFlow-QA" and (.private|not)')" = true
python3 scripts/repo-checks.py validate
python3 scripts/repo-checks.py scan --history
test -z "$(git ls-remote --refs origin)"
git push --dry-run origin HEAD:refs/heads/main
git push origin HEAD:refs/heads/main
test "$(gh api repos/kaviigfr/ProjectFlow-QA/branches/main --jq .commit.sha)" = "$QA_EXPECTED_SHA"
gh run list -R kaviigfr/ProjectFlow-QA --workflow ci.yml --branch main --commit "$QA_EXPECTED_SHA"
```

Watch the exact database-free run with
`gh run watch <run-id> -R kaviigfr/ProjectFlow-QA --exit-status`.
Verify the public README and only the sanitized unit counts and report
artifacts. The separately gated live workflow requires fresh isolated fixtures
and separate runner authorization.
