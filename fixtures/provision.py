#!/usr/bin/env python3
"""Plan, apply, or verify dedicated ProjectFlow QA fixtures."""

import argparse
import base64
import fcntl
import getpass
import json
import os
from pathlib import Path
import re
import sys
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener
from uuid import UUID

BACKEND = "http://127.0.0.1:58080"
AUTH = "http://localhost:58000"
MAIL = "http://127.0.0.1:58025"
APPROVAL = "APPROVE-ISOLATED-QA-FIXTURES"
ROOT = Path(__file__).resolve().parent


class FixtureError(Exception):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


HTTP = build_opener(ProxyHandler({}), NoRedirect())


def check(condition, message):
    if not condition:
        raise FixtureError(message)


def call(path, token=None, method="GET", body=None, statuses=(200,), base=BACKEND):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if body is not None:
        headers["Content-Type"] = "application/json"
    req = Request(base + path, None if body is None else json.dumps(body).encode(), headers, method=method)
    try:
        r = HTTP.open(req, timeout=5)
    except HTTPError as error:
        r = error
    with r:
        check(r.status in statuses, f"Unexpected HTTP {r.status} for {method}; response omitted.")
        if r.status != 200 and method == "GET":
            return None
        if base == MAIL:
            return None
        raw = r.read(1_000_001)
    check(len(raw) <= 1_000_000, "Unexpected response size.")
    return json.loads(raw) if raw else None


def uuid(value):
    return str(UUID(value))


def items(payload):
    if isinstance(payload, list):
        return payload
    check(isinstance(payload, dict) and not payload.get("nextCursor"), "Unexpected or incomplete listing.")
    return payload["items"]


class Journal:
    def __init__(self, namespace, subject_ids):
        self.file = ROOT / ".local" / f"{namespace}.json"
        self.state = json.loads(self.file.read_text()) if self.file.exists() else {
            "subjects": subject_ids, "records": {}, "pending": None
        }
        check(self.state["subjects"] == subject_ids, "Session subjects differ from the recorded fixture identities.")
        check(not self.state["pending"], "An earlier create is unresolved. Review the journal before any retry.")

    def save(self):
        temp = self.file.with_suffix(".tmp")
        with os.fdopen(os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "w") as stream:
            json.dump(self.state, stream, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
        temp.replace(self.file)

    def ensure(self, key, existing, label_field, payload, path, token, apply):
        records = self.state["records"]
        matches = [record for record in existing if record.get(label_field) == payload[label_field]]
        if key in records:
            check(len(matches) == 1 and matches[0]["id"] == records[key],
                  f"{key} differs from the journal or is missing.")
            return matches[0]
        check(not matches, f"Naming collision at {key}. Choose a fresh namespace or reconcile manually.")
        check(apply, f"{key} has not been provisioned.")
        self.state["pending"] = key
        self.save()
        record = call(path, token, "POST", payload, (201,))
        check(record.get(label_field) == payload[label_field], f"Unexpected create response for {key}.")
        records[key] = uuid(record["id"])
        self.state["pending"] = None
        self.save()
        return record


def validate_args(args):
    check(re.fullmatch(r"pfqa-[0-9a-f]{12}", args.namespace), "Invalid QA namespace.")
    if args.mode == "apply":
        check(args.approval == APPROVAL, "Explicit fixture approval is required.")
    for key, fixed in {
        "PROJECTFLOW_BACKEND_URL": BACKEND,
        "PROJECTFLOW_FRONTEND_URL": "http://localhost:53000",
        "PROJECTFLOW_AUTH_URL": AUTH,
        "PROJECTFLOW_MAILPIT_URL": MAIL,
    }.items():
        check(os.environ.get(key, fixed) == fixed, f"{key} must match the isolated endpoint exactly.")


def connect(manifest, namespace):
    health = call("/actuator/health")
    check(health.get("status") == "UP", "Isolated backend is unhealthy.")
    keys = call("/auth/v1/.well-known/jwks.json", base=AUTH)
    check(any(key.get("alg") == "ES256" for key in keys["keys"]), "Local Auth key check failed.")
    call("/readyz", base=MAIL)
    tokens, ids = {}, {}
    for org in manifest["organizations"]:
        for person in org["identities"]:
            key = person["key"]
            expected_id = uuid(input(f"Approved local Auth subject UUID for {key}: ").strip())
            token = getpass.getpass(f"Local access token for {key}: ")
            parts = token.split(".")
            check(len(parts) == 3, f"Expected a local Auth session for {key}.")
            claims = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
            check(claims.get("iss") == f"{AUTH}/auth/v1" and claims.get("sub") == expected_id
                  and claims.get("email") == f"{namespace}-{key}@example.test",
                  f"Session issuer, subject, or synthetic email differs for {key}.")
            actual = uuid(call("/api/v1/users/me", token)["id"])
            check(actual == expected_id and actual not in ids.values(), f"Unexpected or reused subject for {key}.")
            tokens[key], ids[key] = token, actual
    return tokens, ids


def profiles(args, tokens, ids):
    missing = []
    for key, token in tokens.items():
        name = f"{args.namespace}-{key}"
        profile = call("/api/v1/users/me/profile", token, statuses=(200, 404))
        if profile is None:
            check(args.mode == "apply", f"{key} has no fixture profile.")
            missing.append((key, name))
        else:
            check(profile["fullName"] == name and profile["id"] == ids[key],
                  f"{key} has an existing unrelated profile.")
    for key, name in missing:
        profile = call("/api/v1/users/me", tokens[key], "POST", {"fullName": name})
        check(profile["fullName"] == name and profile["id"] == ids[key],
              f"Unexpected profile response for {key}.")


def project_data(args, journal, org_path, owner_token, project, ids):
    apply = args.mode == "apply"
    key = project["key"]
    projects = f"{org_path}/projects"
    record = journal.ensure(key, items(call(projects, owner_token)), "name",
                            {"name": f"{args.namespace}-{key}"}, projects, owner_token, apply)
    base = f"{projects}/{uuid(record['id'])}"
    sprint_ids = {}
    for sprint in project["sprints"]:
        sk = sprint["key"]
        payload = {k: sprint[k] for k in ("startDate", "endDate")}
        payload["name"] = f"{args.namespace}-{sk}"
        record = journal.ensure(sk, items(call(f"{base}/sprints", owner_token)), "name",
                                payload, f"{base}/sprints", owner_token, apply)
        check(all(record[k] == v for k, v in payload.items()), f"Sprint data drift at {sk}.")
        sprint_ids[sk] = uuid(record["id"])

    for task in project["tasks"]:
        tk = task["key"]
        payload = {"title": f"{args.namespace}-{tk}", "status": task["status"],
                   "priority": task["priority"], "assigneeId": ids.get(task["assignee"])}
        tasks = f"{base}/tasks"
        record = journal.ensure(tk, items(call(tasks, owner_token)), "title", payload,
                                tasks, owner_token, apply)
        check(all(record.get(k) == v for k, v in payload.items()), f"Task data drift at {tk}.")
        planning = {"sprintId": sprint_ids.get(task["sprint"]), "storyPoints": task["storyPoints"]}
        if any(record.get(k) != v for k, v in planning.items()):
            check(apply and all(record.get(k) is None for k in planning), f"Planning data drift at {tk}.")
            record = call(f"{tasks}/{uuid(record['id'])}/planning", owner_token, "PATCH", planning)
            check(all(record.get(k) == v for k, v in planning.items()), f"Unexpected planning result at {tk}.")

    for sprint in project["sprints"]:
        sk = sprint["key"]
        route = f"{base}/sprints/{sprint_ids[sk]}"
        status = call(route, owner_token)["status"]
        if apply and status == "PLANNED" and sprint["status"] in {"ACTIVE", "COMPLETED"}:
            status = call(f"{route}/start", owner_token, "POST", {})["status"]
        if apply and status == "ACTIVE" and sprint["status"] == "COMPLETED":
            status = call(f"{route}/complete", owner_token, "POST", {})["status"]
        check(status == sprint["status"], f"Sprint lifecycle drift at {sk}.")


def run(args, manifest, tokens, ids):
    journal = Journal(args.namespace, ids)
    for org in manifest["organizations"]:
        org_id = journal.state["records"].get(f"org-{org['key']}")
        for person in org["identities"]:
            visible = items(call("/api/v1/organizations", tokens[person["key"]]))
            allowed = {org_id} if org_id else set()
            check({entry["id"] for entry in visible} <= allowed,
                  f"Unexpected existing membership for {person['key']}.")
    profiles(args, tokens, ids)
    org_paths = {}
    for org in manifest["organizations"]:
        key = org["key"]
        owner = f"owner-{key}"
        owner_token = tokens[owner]
        path = "/api/v1/organizations"
        slug = f"{args.namespace}-{key}"
        record = journal.ensure(f"org-{key}", items(call(path, owner_token)), "slug",
                                {"slug": slug, "name": slug}, path, owner_token, args.mode == "apply")
        check(record["name"] == slug, f"Organization label drift for {key}.")
        org_paths[key] = f"{path}/{uuid(record['id'])}"

    for org in manifest["organizations"]:
        key = org["key"]
        owner_token = tokens[f"owner-{key}"]
        org_path = org_paths[key]
        directory = items(call(f"{org_path}/members?limit=50", owner_token))
        expected = {ids[p["key"]]: p["role"] for p in org["identities"]}
        actual = {m["id"]: m["role"] for m in directory}
        check(actual == expected, f"Tenant {key.upper()} roles are incomplete or unexpected. Review invitations.")
        for person in org["identities"]:
            visible = items(call("/api/v1/organizations", tokens[person["key"]]))
            check({entry["id"] for entry in visible} == {org_path.rsplit("/", 1)[-1]},
                  f"Unexpected organization memberships for {person['key']}.")

    for org in manifest["organizations"]:
        key = org["key"]
        for project in org["projects"]:
            project_data(args, journal, org_paths[key], tokens[f"owner-{key}"], project, ids)
    print("Baseline fixture profiles, roles, projects, tasks, and sprints verified.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "apply", "verify"))
    parser.add_argument("namespace")
    parser.add_argument("--approval")
    args = parser.parse_args()
    validate_args(args)
    manifest = json.loads((ROOT / "manifest.json").read_text())
    if args.mode == "plan":
        for org in manifest["organizations"]:
            projects = org["projects"]
            print(f"Tenant {org['key'].upper()}: {len(org['identities'])} identities, {len(projects)} projects, "
                  f"{sum(len(p['tasks']) for p in projects)} tasks, {sum(len(p['sprints']) for p in projects)} sprints.")
        print("Plan only. No network or fixture state accessed.")
        return
    check(args.mode != "verify" or (ROOT / ".local" / f"{args.namespace}.json").is_file(),
          "No fixture journal is available for this namespace.")
    check(sys.stdin.isatty(), "Run in an interactive terminal so tokens can be entered without echo.")
    tokens, ids = connect(manifest, args.namespace)
    local = ROOT / ".local"
    local.mkdir(mode=0o700, exist_ok=True)
    lock = local / f"{args.namespace}.lock"
    with os.fdopen(os.open(lock, os.O_CREAT | os.O_WRONLY, 0o600), "w") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(args, manifest, tokens, ids)


if __name__ == "__main__":
    try:
        main()
    except FixtureError as error:
        sys.exit(str(error))
    except (OSError, ValueError, KeyError, TypeError, EOFError, KeyboardInterrupt):
        sys.exit("Fixture operation stopped. Preserve the journal and review the environment before retrying.")
