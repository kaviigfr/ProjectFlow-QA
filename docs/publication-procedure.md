# ProjectFlow QA publication procedure

The original private checkout and its fixture data are preserved. The sanitized
release clone uses the confirmed GitHub noreply identity. The public destination
`kaviigfr/ProjectFlow-QA` existed and was empty when checked on December 1, 2026.

The [publication clearance](publication-clearance.md) records the approved scope.
The [beta compatibility report](official-beta-compatibility.md) records the
application revision and test evidence.

Before the initial push, set `QA_EXPECTED_SHA` to the full final candidate SHA
recorded in the publication handoff. A commit cannot contain its own hash. After
publication, the `v1.0.0` release tag records that exact commit and can be used
to recover the pin in a checkout that has fetched the tag.

```sh
set -eu
: "${QA_EXPECTED_SHA:?Set the exact approved QA commit}"
test "$(git rev-parse HEAD)" = "$QA_EXPECTED_SHA"
test "$(git branch --show-current)" = main
test -z "$(git status --porcelain)"
test "$(git remote get-url origin)" = https://github.com/kaviigfr/ProjectFlow-QA.git
test "$(git remote get-url --push origin)" = https://github.com/kaviigfr/ProjectFlow-QA.git
test "$(git config user.email)" = 178264575+kaviigfr@users.noreply.github.com
test "$(gh api repos/kaviigfr/ProjectFlow-QA --jq '.full_name == "kaviigfr/ProjectFlow-QA" and (.private|not)')" = true
python3 scripts/repo-checks.py validate
python3 scripts/repo-checks.py scan --history
git fsck --full
remote_refs=$(git ls-remote origin)
test -z "$remote_refs"
git -c push.followTags=false push --dry-run origin "${QA_EXPECTED_SHA}:refs/heads/main"
git -c push.followTags=false push origin "${QA_EXPECTED_SHA}:refs/heads/main"
test "$(gh api repos/kaviigfr/ProjectFlow-QA/branches/main --jq .commit.sha)" = "$QA_EXPECTED_SHA"
gh run list -R kaviigfr/ProjectFlow-QA --workflow ci.yml --branch main --commit "$QA_EXPECTED_SHA"
```

Watch the exact database-free run with
`gh run watch <run-id> -R kaviigfr/ProjectFlow-QA --exit-status`.
Verify the public README and only the sanitized unit counts and report
artifacts. The separately gated live workflow requires fresh isolated fixtures
and separate runner authorization.

After all database-free jobs pass, publish the source-only release against
`QA_EXPECTED_SHA`. Verify the release pin from a checkout that has fetched the
public tags.

```sh
test "$(git rev-parse 'refs/tags/v1.0.0^{commit}')" = "$QA_EXPECTED_SHA"
```
