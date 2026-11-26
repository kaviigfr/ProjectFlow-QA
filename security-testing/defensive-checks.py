"""Read-only control checks against known ProjectFlow fixture routes."""

from datetime import datetime
import importlib.util
import json
import os
from pathlib import Path
import sys
from urllib.error import HTTPError
from urllib.request import Request
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("fixture_harness", ROOT/"fixtures"/"disposable-batch.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


def request(base, path, token=None, origin=None):
    if base not in (h.APP, h.API) or not path.startswith("/") or path.startswith("//"):
        raise ValueError("Route outside the approved local origins")
    headers = {"Accept":"application/json"}
    if token:
        headers["Authorization"] = "Bearer "+token
    if origin:
        headers.update({"Origin":origin, "Access-Control-Request-Method":"GET",
                        "Access-Control-Request-Headers":"Authorization"})
    req = Request(base+path, headers=headers, method="OPTIONS" if origin else "GET")
    try:
        response = h.open_local.open(req, timeout=6)
    except HTTPError as ex:
        response = ex
    with response:
        body = response.read(1_000_000)
        try:
            parsed = json.loads(body)
        except ValueError:
            parsed = None
        return response.status, response.headers, parsed


def main():
    os.umask(0o077)
    h.preflight()
    local = h.PRIVATE
    journal = json.loads((local/"pfqa-202611270001.json").read_text())["records"]
    work = json.loads((local/"pfqa-202611270003-batch.json").read_text())
    h.require(work["complete"] and work["previous_preserved"], "Verified Batch 4 disposable state is required.")
    accounts = json.loads((local/"pfqa-202611270001-credentials.json").read_text())
    token = {name:h.login(accounts[name]) for name in ("owner-a","admin-a","member-a1","member-b")}
    identity = "/api/v1/users/me"
    a = "/api/v1/organizations/" + journal["org-a"]
    project = a + "/projects/" + journal["a1"]
    new = "/api/v1/organizations/" + work["records"]["organization"]
    results = []

    def check(name, observed, condition):
        results.append({"id":name,"status":"PASS" if condition else "FAIL","observation":observed})

    status,headers,_ = request(h.API, identity)
    check("SEC-AUTH-ANON",f"HTTP {status}; Bearer challenge present: {headers.get('WWW-Authenticate','').startswith('Bearer')}",
          status==401 and headers.get("WWW-Authenticate","").startswith("Bearer"))
    status,_,_ = request(h.API, identity, "invalid-fixture-token")
    check("SEC-AUTH-INVALID",f"HTTP {status}",status==401)
    status,_,data = request(h.API, identity, token["member-a1"])
    check("SEC-AUTH-VALID",f"HTTP {status}; expected subject matches: {status==200 and data.get('id')==accounts['member-a1']['id']}",
          status==200 and data.get("id")==accounts["member-a1"]["id"])

    status,_,data = request(h.API, new+"/invitations", token["member-a1"])
    check("SEC-VERTICAL-READ",f"HTTP {status}; manager-only invitation list",
          status==403 and data.get("code")=="TEAM_FORBIDDEN")
    status,_,data = request(h.API, new+"/invitations", token["admin-a"])
    check("SEC-MANAGER-READ",f"HTTP {status}; accepted entries present: {status==200 and len(data.get('items',[]))==2}",
          status==200 and len(data.get("items",[]))==2)

    paths = (a, project, project+"/tasks/"+journal["a1-t1"], project+"/sprints/"+journal["a1-s1"])
    outcomes = [request(h.API, path, token["member-b"])[0] for path in paths]
    check("SEC-TENANT-NESTED","Organization/project/task/sprint HTTP: "+", ".join(map(str,outcomes)),outcomes==[404]*4)

    status,_,data = request(h.API, a+"/chats", token["owner-a"])
    if status==200:
        owned = [row for row in data if row.get("kind")=="DIRECT"]
        private = [row for row in data if row.get("name")=="pfqa-202611270001-private-a"]
        h.require(len(owned)==len(private)==1, "Expected named fixture conversations are missing.")
        dm = a+"/chats/"+str(h.UUID(owned[0]["id"]))+"/messages"
        private_messages = a+"/chats/"+str(h.UUID(private[0]["id"]))+"/messages"
        codes = [request(h.API, dm, token["admin-a"])[0], request(h.API, dm, token["member-b"])[0],
                 request(h.API, private_messages, token["member-a1"])[0]]
        check("SEC-PARTICIPANTS","Nonparticipant ADMIN, cross-tenant DM and private channel reader HTTP: "+", ".join(map(str,codes)),codes==[404]*3)
    else:
        check("SEC-PARTICIPANTS",f"Authorized fixture list returned HTTP {status}",False)

    status,headers,_ = request(h.APP,"/login")
    csp = headers.get("Content-Security-Policy","")
    flags = ["frame-ancestors 'none'", "object-src 'none'", "form-action 'self'"]
    secure = (status==200 and all(flag in csp for flag in flags)
              and headers.get("X-Frame-Options")=="DENY" and headers.get("X-Content-Type-Options")=="nosniff"
              and headers.get("Referrer-Policy")=="no-referrer" and "camera=()" in headers.get("Permissions-Policy",""))
    check("SEC-HEADERS",f"HTTP {status}; verified framing, CSP, MIME, referrer and permissions controls: {secure}",secure)

    for label,origin in (("UNTRUSTED","https://qa-origin.example.test"),("SEPARATE-FRONTEND",h.APP)):
        status,headers,_ = request(h.API,identity,origin=origin)
        received = headers.get("Access-Control-Allow-Origin") is not None
        check("SEC-CORS-"+label,f"Backend preflight HTTP {status}; allow-origin present: {received}",status==403 and not received)

    status,_,data = request(h.API,"/actuator/health")
    keys = sorted(data.keys()) if isinstance(data,dict) else []
    check("SEC-HEALTH-REDACTION",f"HTTP {status}; top-level fields limited to status/groups: {set(keys)<={'status','groups'}}",
          status==200 and isinstance(data,dict) and data.get("status")=="UP" and set(keys)<={"status","groups"})
    status,_,data = request(h.API,a+"/members?limit=50",token["member-a1"])
    member_fields = {"id","fullName","role"}
    rows = data.get("items",[]) if status==200 and isinstance(data,dict) else []
    clean = len(rows)==4 and all(set(row)==member_fields for row in rows)
    check("SEC-DIRECTORY-REDACTION",f"HTTP {status}; four entries expose only fixture ID, name and role: {clean}",
          status==200 and clean)

    status,_,data = request(h.API, a+"/tasks/mine?limit=51", token["member-a1"])
    check("SEC-BOUNDARY",f"Out-of-contract page size returned HTTP {status}",status==400 and isinstance(data,dict) and bool(data.get("code")))

    results.extend([
        {"id":"SEC-EXPIRED","status":"BLOCKED","observation":"No genuine expired fixture token was available for replay."},
        {"id":"SEC-ZAP","status":"NOT RUN","observation":"Use the separate local-only passive procedure when ZAP is available."},
    ])
    now = datetime.now(ZoneInfo("Asia/Colombo"))
    output = local/"security"/now.strftime("%Y%m%d-%H%M%S")
    output.mkdir(parents=True,mode=0o700)
    evidence = {"recorded":now.isoformat(),"checks":results}
    (output/"results.json").write_text(json.dumps(evidence,indent=2)+"\n")
    print(json.dumps(evidence,indent=2))
    if any(row["status"]=="FAIL" for row in results):
        sys.exit(1)


if __name__=="__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, h.Stop):
        sys.exit("Defensive checks stopped; private inputs and response bodies omitted.")
