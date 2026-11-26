"""Run the exact, single-use write approval for pfqa-202611270003."""

import importlib.util
import json
import os
from pathlib import Path
import sys
from urllib.parse import parse_qs, urlsplit
from uuid import uuid4

spec = importlib.util.spec_from_file_location("disposable_harness", Path(__file__).with_name("disposable-batch.py"))
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
NS = "pfqa-202611270003"
h.STATE = h.PRIVATE / (NS + "-batch.json")
h.state = {"namespace": NS, "outcomes": [], "records": {}}
api, require, stage, record, remember = h.api, h.require, h.stage, h.record, h.remember


def previous_disposable_snapshot():
    queries = []
    for table in ("organizations", "organization_memberships", "organization_invitations", "projects",
                  "tasks", "sprints", "sprint_history", "task_activity", "task_comments", "notifications",
                  "chat_conversations", "chat_participants", "chat_messages", "comment_mentions"):
        key = "id" if table == "organizations" else "organization_id"
        queries.append(f"""SELECT '{table}',count(*),md5(coalesce(string_agg(x, '' ORDER BY x),''))
            FROM (SELECT row_to_json(t)::text x FROM projectflow.{table} t
            WHERE {key} IN (SELECT id FROM projectflow.organizations
            WHERE slug IN ('pfqa-202611270002-work','pfqa-202611270002-sole-owner'))) scoped""")
    queries.append("""SELECT 'identity_mapping',count(*),md5(coalesce(string_agg(
      a.id::text||':'||a.email||':'||a.email_confirmed_at::text||':'||p.full_name, '' ORDER BY a.id),''))
      FROM auth.users a JOIN projectflow.app_users p ON p.id=a.id
      WHERE p.full_name='pfqa-202611270002-profile-probe' AND a.email_confirmed_at IS NOT NULL""")
    return h.db(" UNION ALL ".join(queries))


def execute():
    accounts = json.loads((h.PRIVATE / "pfqa-202611270001-credentials.json").read_text())
    tokens = {alias:h.login(accounts[alias]) for alias in ("owner-a", "admin-a", "member-a1")}
    owner, admin, member = (tokens[alias] for alias in ("owner-a", "admin-a", "member-a1"))
    member_id = accounts["member-a1"]["id"]
    admin_id = accounts["admin-a"]["id"]
    stage("B4-SETUP")
    org_id = remember("organization", api(h.ORGS, owner, "POST", {"name": NS, "slug": NS}, 201))
    org = h.ORGS + "/" + org_id
    require(api(org, owner)["membershipRole"] == "OWNER", "New organization OWNER role differs.")
    for alias, role in (("admin-a", "ADMIN"), ("member-a1", "MEMBER")):
        email = accounts[alias]["email"]
        invitation = api(org + "/invitations", owner, "POST", {"email": email, "role": role}, 201)
        link = urlsplit(invitation["developmentLink"])
        parameters = parse_qs(link.fragment, strict_parsing=True)
        require((link.scheme, link.netloc, link.path) == ("http", "localhost:53000", "/invitations/accept")
                and not link.query and set(parameters) == {"token"} and len(parameters["token"]) == 1
                and invitation["invitation"]["email"] == email and invitation["invitation"]["role"] == role,
                "Development invitation mismatch.")
        accepted = api("/api/v1/invitations/accept", tokens[alias], "POST", {"token": parameters["token"][0]})
        require(accepted["organizationId"] == org_id and api(org, tokens[alias])["membershipRole"] == role,
                "Invitation role or scope differs.")
    record("B4-SETUP", "One disposable organization and two accepted development invitations; exact actor roles verified.")

    stage("B4-PRJ")
    projects = org + "/projects"
    project_id = remember("project", api(projects, admin, "POST", {"name": NS + "-original"}, 201))
    project = projects + "/" + project_id
    renamed = NS + "-renamed"
    api(project, admin, "PATCH", {"name": renamed})
    require(api(project, member)["name"] == renamed, "Member did not see Admin's renamed project.")
    api(projects, admin, "POST", {}, 400, "INVALID_INPUT")
    require(len(api(projects, admin)["items"]) == 1, "An unexpected project was created.")
    record("B4-PRJ", "Admin created and renamed the project; Member readback matched; missing name returned 400.")

    stage("B4-TASK")
    tasks = project + "/tasks"
    assigned_id = remember("assigned", api(tasks, admin, "POST", {"title": NS + "-assigned", "assigneeId": member_id}, 201))
    unassigned_id = remember("unassigned", api(tasks, admin, "POST", {"title": NS + "-unassigned"}, 201))
    assigned, unassigned = tasks + "/" + assigned_id, tasks + "/" + unassigned_id
    old_assigned, old_unassigned = api(assigned, member), api(unassigned, member)
    api(assigned, member, "PATCH", {"title": NS + "-member-edit"}, 403, "TASK_WRITE_FORBIDDEN")
    api(unassigned, member, "PATCH", {"status": "IN_REVIEW"}, 403, "TASK_WRITE_FORBIDDEN")
    require(api(assigned, admin) == old_assigned and api(unassigned, admin) == old_unassigned,
            "Rejected task changes altered state.")
    record("B4-TASK", "Assigned non-status edit and unassigned status edit returned 403; both task records were unchanged.")

    stage("B4-SPR-002")
    for points in (1, 2, 3, 5, 8, 13, 21, None):
        require(api(assigned + "/planning", admin, "PATCH", {"storyPoints": points})["storyPoints"] == points,
                "Expected story points were not preserved.")
    require(api(assigned, member)["storyPoints"] is None, "Unset story points did not persist.")
    record("B4-SPR-002", "All seven supported estimates and explicit unset passed, including readback.")

    stage("B4-SPR-003")
    sprints = project + "/sprints"
    sprint_id = remember("sprint", api(sprints, admin, "POST", {
        "name": NS + "-active-probe", "startDate": "2026-11-27", "endDate": "2026-12-04",
    }, 201))
    sprint = sprints + "/" + sprint_id
    require(api(sprint + "/start", admin, "POST", {})["status"] == "ACTIVE", "Sprint did not start.")
    task = api(assigned + "/planning", admin, "PATCH", {"sprintId": sprint_id})
    require(task["sprintId"] == sprint_id and task["status"] != "DONE", "Unfinished task scope mismatch.")
    api(sprint + "/complete", admin, "POST", {}, 400, "UNFINISHED_CHOICE_REQUIRED")
    require(api(sprint, admin)["status"] == "ACTIVE" and api(assigned, member) == task,
            "Rejected completion changed sprint or task.")
    record("B4-SPR-003", "Completion without disposition returned 400; sprint stayed ACTIVE and task stayed assigned.")

    stage("B4-COL-NOT")
    comments = assigned + "/comments"
    message = f"Batch 4 synthetic QA mention @[{admin_id}]"
    comment = api(comments, member, "POST", {"body": message, "requestId": str(uuid4())}, 201)
    comment_id = remember("comment", comment)
    notifications = org + "/notifications"
    authorize = lambda token: [x for x in api(notifications, token)["items"]
                               if x["taskId"] == assigned_id and x["kind"] == "MENTION"]
    require(len(authorize(admin)) == 1 and not authorize(owner) and not authorize(member),
            "Mention notification does not match recipient scope.")
    api(comments + "/" + comment_id, admin, "PATCH", {"body": "Unapproved nonauthor edit", "version": comment["version"]},
        403, "COMMENT_AUTHOR_REQUIRED")
    rows = api(comments, member)["items"]
    require(any(c["id"] == comment_id and c["body"] == message and c["version"] == comment["version"] for c in rows),
            "Rejected nonauthor edit altered comment.")
    record("B4-COL-NOT", "Only mentioned Admin received the notification; nonauthor edit returned 403 and comment was unchanged.")

    stage("B4-ROLE")
    member_path = org + "/members/" + member_id
    for role in ("ADMIN", "MEMBER"):
        require(api(member_path, owner, "PATCH", {"role": role})["role"] == role
                and api(org, member)["membershipRole"] == role, "Approved role transition differs.")
    record("B4-ROLE", "Owner promoted Member A1 to ADMIN and restored MEMBER; both roles matched authenticated readback.")


def verify_new_counts():
    expected = {"organization_memberships":3, "organization_invitations":2,
                "projects":1, "tasks":2, "sprints":1, "task_comments":1,
                "comment_mentions":1, "notifications":2}
    scope = f"SELECT id FROM projectflow.organizations WHERE slug='{NS}'"
    require(h.db("SELECT count(*) FROM projectflow.organizations WHERE id IN ("+scope+")") == "1",
            "Expected disposable organization not found.")
    queries = [f"SELECT '{table}',count(*) FROM projectflow.{table} WHERE organization_id IN ({scope})"
               for table in expected]
    rows = (entry.split("|") for entry in h.db(" UNION ALL ".join(queries)).splitlines())
    actual = {key:int(value) for key,value in rows}
    require(actual == expected, "Disposable record counts differ from the approved run.")
    return {"organizations":1, **actual}


def main():
    os.umask(0o077)
    require(sys.argv[1:] in (["--apply-approved"], ["--verify-previous"]), "Explicit mode required.")
    h.preflight()
    baseline = h.baseline()
    second = previous_disposable_snapshot()
    batch2 = json.loads((h.PRIVATE / "pfqa-202611270002-batch.json").read_text())
    require(baseline == batch2["baseline_before"], "Original fixture baseline differs.")
    if sys.argv[1] == "--verify-previous":
        previous = json.loads(h.STATE.read_text())
        require(previous["first_before"] == baseline and previous["second_before"] == second,
                "One previous namespace changed.")
        print("Both previous fixture snapshots unchanged.")
        if previous.get("complete"):
            print("Disposable counts:", json.dumps(verify_new_counts()))
        return
    require(not h.STATE.exists(), "Existing Batch 4 marker. Refusing replay.")
    require(h.db(f"SELECT count(*) FROM projectflow.organizations WHERE slug LIKE '{NS}%'") == "0",
            "New namespace already in use.")
    h.state.update(first_before=baseline, second_before=second)
    with h.STATE.open("x") as marker:
        json.dump(h.state, marker)
    try:
        execute()
        h.state["complete"] = True
    finally:
        h.state["previous_preserved"] = h.baseline() == baseline and previous_disposable_snapshot() == second
        h.persist()
        print("Both previous fixture snapshots unchanged:", h.state["previous_preserved"], flush=True)
    require(h.state["previous_preserved"], "One previous namespace changed.")


if __name__ == "__main__":
    try:
        main()
    except h.Stop as failure:
        sys.exit(str(failure))
    except Exception as failure:
        sys.exit("Stopped on " + type(failure).__name__ + "; preserve and review private state.")
