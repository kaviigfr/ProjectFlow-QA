"""Database-free repository validation and redacted, high-confidence secret checks."""
import argparse
import ast
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = {
    "private key": rb"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----",
    "GitHub token": rb"(?:gh[pousr]_[A-Za-z0-9]{24,}|github_pat_[A-Za-z0-9_]{30,})",
    "AWS key": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "JWT": rb"eyJ[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}\.[A-Za-z0-9_-]{12,}",
    "credential URL": rb"(?:postgres(?:ql)?|mysql)://[^\s/]+:[^\s/]+@",
    "hosted Supabase URL": rb"https://[a-z0-9]{16,}\.supabase\.co",
    "password assignment": rb"(?im)^[ \t]*(?:DB_PASSWORD|PGPASSWORD|PROJECTFLOW_TEST_PASSWORD)[ \t]*=[ \t]*['\"]?[A-Za-z0-9!_\-]{10,}",
    "vendor API key": rb"(?<![A-Za-z0-9_-])(?:sk-(?:proj-)?[A-Za-z0-9_-]{32,}|xox[baprs]-[0-9A-Za-z-]{16,}|AIza[0-9A-Za-z_-]{35})",
}
ARTIFACT = re.compile(r"(?:^|/)(?:\.local|node_modules|target|\.auth|\.aws|\.ssh)(?:/|$)|\.(?:png|har|zip|jtl|pem|p12|dump|webm)$", re.I)


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def candidates():
    return sorted({line for line in git("ls-files", "-co", "--exclude-standard", "-z").decode().split("\0") if line})


def validate():
    files = candidates()
    for name in files:
        path = ROOT / name
        if path.suffix == ".py":
            ast.parse(path.read_text(), filename=name)
        elif path.suffix == ".json":
            json.loads(path.read_text())
        elif path.suffix in (".xml", ".jmx"):
            ElementTree.parse(path)
        if path.suffix != ".md":
            continue
        for target in re.findall(r"\]\(([^)]+)\)", path.read_text()):
            target = target.strip("<>")
            if re.match(r"^[a-z][a-z+.-]*:", target, flags=re.I):
                continue
            file, _, anchor = target.partition("#")
            resolved = (path.parent / unquote(file)).resolve() if file else path
            if not resolved.is_relative_to(ROOT) or not resolved.exists():
                raise ValueError(f"Broken local reference in {name}")
            if anchor and resolved.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", resolved.read_text(), re.M)
                slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                if unquote(anchor) not in slugs:
                    raise ValueError(f"Broken Markdown anchor in {name}")
    print(f"Repository validation passed for {len(files)} candidate files.")


def scan(history):
    files = candidates()
    fixed = []
    # Local archives may supply exact values for a stronger comparison. CI never requires those files.
    for path in (ROOT / "fixtures/.local").glob("*-credentials.json"):
        for account in json.loads(path.read_text()).values():
            fixed.extend(str(v).encode() for k, v in account.items() if k in ("email", "id", "password") and v)
    issues = set()

    def inspect(name, payload):
        if ARTIFACT.search(name) or Path(name).name == ".env":
            issues.add((name, "private or generated artifact"))
        for label, pattern in PATTERNS.items():
            if re.search(pattern, payload):
                issues.add((name, label))
        if any(value in payload for value in fixed):
            issues.add((name, "exact private fixture value"))

    for name in files:
        inspect(name, (ROOT / name).read_bytes())
    blobs = 0
    if history:
        for line in git("rev-list", "--objects", "--all").decode().splitlines():
            oid, _, name = line.partition(" ")
            if not name or git("cat-file", "-t", oid).strip() != b"blob":
                continue
            inspect(name, git("cat-file", "blob", oid))
            blobs += 1
        inspect("Git commit messages", git("log", "--all", "--format=%B"))
    for name, label in sorted(issues):
        print(f"{name}: {label} (value withheld)")
    if issues:
        raise SystemExit(1)
    print(f"Redacted secret scan passed: {len(files)} candidate paths, {blobs} reachable history blobs.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("check", choices=("validate", "scan"))
    parser.add_argument("--history", action="store_true")
    options = parser.parse_args()
    validate() if options.check == "validate" else scan(options.history)
