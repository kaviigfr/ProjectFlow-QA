# Publication procedure

The owner approved a separate local identity rewrite using the exact GitHub-provided noreply address. Publication and final license application require separate approval. Review the [release audit](public-release-audit.md) first. The steps below preserve the current repository and only prepare its intended `main` branch for publication.

## Confirm the identity and prepare the source branch

Copy the exact GitHub-provided address shown in **GitHub → Settings → Emails** for the publishing account. Copy the address as displayed, including any numeric prefix. The local remote URL does not establish which noreply address belongs to that account. Repository-level Git configuration affects future commits only. [GitHub commit email settings](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

After approval, set that identity locally and commit the reviewed release changes. Keep any license decision separate and apply a license only with express approval. Review staged paths before committing.

```sh
read -r QA_NOREPLY
git config --local user.email "$QA_NOREPLY"
git status --short
git add -- README.md .gitignore automation/java-qa/src/test/java/qa/ApiRegressionTest.java docs reports/consolidated reports/test-results/accelerated-batch-6.md
git diff --cached --check
git diff --cached --stat
git commit -m 'docs(qa): finalize portfolio release preparation'
```

## Rewrite a separate publication clone

Install `git-filter-repo` from its official distribution before running the approved procedure. The mailmap rewrites author and committer address metadata. Use a fresh clone so the existing QA branch, ignored fixtures, and local tooling refs remain intact. Confirm that the one old identity belongs to the owner before generating a protected mailmap. Back up original refs privately. Compare every mapped commit’s tree, message, timestamps, author and committer names, and mapped parent list. Refuse the rewritten candidate if those checks fail. [git-filter-repo reference](https://github.com/newren/git-filter-repo/blob/main/Documentation/git-filter-repo.txt)

Run from the source repository after approval and after the intended publication changes have been committed. Enter the same exact GitHub noreply address when prompted.

```sh
set -eu
umask 077
command -v git-filter-repo >/dev/null
test -z "$(git status --porcelain)"
source_repo="$(git rev-parse --show-toplevel)"
original_tree="$(git rev-parse 'main^{tree}')"
publication_dir="$(mktemp -d)"
read -r QA_NOREPLY
export QA_NOREPLY
git clone --no-local --single-branch --no-tags --branch main "$source_repo" "$publication_dir/ProjectFlow-QA"
cd "$publication_dir/ProjectFlow-QA"
python3 - "$publication_dir/private-mailmap" <<'PY'
import os
from pathlib import Path
import re
import subprocess
import sys

address = os.environ["QA_NOREPLY"]
if not re.fullmatch(r"[^\s<>@]+@users\.noreply\.github\.com", address, re.I):
    sys.exit("Use the exact GitHub-issued noreply address.")
values = subprocess.check_output(["git", "log", "main", "--format=%ae%n%ce"], text=True).splitlines()
old = {v for v in values if not v.lower().endswith("@users.noreply.github.com")}
if len(old) != 1 or any(not re.fullmatch(r"[^\s<>@]+@[^\s<>@]+", v) for v in old):
    sys.exit("Unexpected history identities. Stop for review.")
Path(sys.argv[1]).write_text(f"<{address}> <{next(iter(old))}>\n")
PY
git filter-repo --mailmap "$publication_dir/private-mailmap" \
  --preserve-commit-hashes --preserve-commit-encoding \
  --prune-empty never --prune-degenerate never
git config --local user.email "$QA_NOREPLY"
test "$(git rev-parse 'main^{tree}')" = "$original_tree"
git log --all --format='%ae%n%ce' | awk 'tolower($0) !~ /@users\.noreply\.github\.com$/ {bad=1} END {exit bad}'
python3 scripts/repo-checks.py validate
python3 scripts/repo-checks.py scan --history
git status --short
git rev-parse main
```

The temporary mailmap includes the old address. Keep it outside Git and retain or remove the private temporary directory according to your local practice.

## Publish only after the final approval

From the validated publication clone, verify the remote and dry-run a normal push. If the remote already has `main`, require a fast-forward: a mismatch stops the procedure. Keep the local agent refs, private fixtures and raw evidence outside the publication clone.

```sh
git remote add origin https://github.com/kaviigfr/ProjectFlow-QA.git
test "$(git remote get-url origin)" = "https://github.com/kaviigfr/ProjectFlow-QA.git"
test -z "$(git status --porcelain)"
remote_main="$(git ls-remote --heads origin refs/heads/main)" || exit 1
if test -n "$remote_main"; then
  git fetch --no-tags origin refs/heads/main || exit 1
  git merge-base --is-ancestor FETCH_HEAD main || exit 1
fi
git push --dry-run origin main && git push -u origin main
```

The proposed rewrite changes commit hashes. This procedure leaves the original repository intact and never uses a force-push. Remote occupancy and GitHub-hosted workflow execution remain unverified.
