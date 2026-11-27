"""Capture an exact anonymous GET list and import it in a network-disabled ZAP container."""
from datetime import datetime
from http import HTTPStatus
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from time import monotonic
from urllib.error import HTTPError
from urllib.request import build_opener, ProxyHandler, HTTPRedirectHandler, Request
from zoneinfo import ZoneInfo

IMAGE = "ghcr.io/zaproxy/zaproxy:stable"
HERE = Path(__file__).resolve().parent
PRIVATE = HERE.parents[1] / "fixtures/.local"
PATHS = (
    ("http://localhost:53000/", 307),
    ("http://localhost:53000/login", 200),
    ("http://127.0.0.1:58080/actuator/health", 200),
    ("http://127.0.0.1:58080/api/v1/users/me", 401),
    ("http://localhost:58000/auth/v1/.well-known/jwks.json", 200),
)
LOCAL = ZoneInfo("Asia/Colombo")


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def capture():
    http = build_opener(ProxyHandler({}), NoRedirect())
    entries = []
    redacted = {"set-cookie", "cookie", "authorization", "proxy-authorization", "apikey"}
    for url, expected in PATHS:
        start = datetime.now(LOCAL)
        t = monotonic()
        request = Request(url, method="GET")
        try:
            response = http.open(request, timeout=5)
        except HTTPError as accepted:
            response = accepted
        with response:
            if response.status != expected:
                raise ValueError("Unexpected isolated capture status")
            raw = response.read(131073)
            if len(raw) > 131072:
                raise ValueError("Capture size exceeded anonymous limit")
            status = response.status
            hdrs = [{"name": k, "value": v} for k,v in response.headers.items() if k.lower() not in redacted]
            mime = response.headers.get("Content-Type", "application/octet-stream")
        wait = round(1000*(monotonic()-t), 2)
        entries.append({"startedDateTime":start.isoformat(),"time":wait,
            "request":{"method":"GET","url":url,"httpVersion":"HTTP/1.1","headers":[],"cookies":[],
                       "queryString":[],"headersSize":-1,"bodySize":0},
            "response":{"status":status,"statusText":HTTPStatus(status).phrase,"httpVersion":"HTTP/1.1",
                        "headers":hdrs,"cookies":[],"redirectURL":"","headersSize":-1,"bodySize":len(raw),
                        "content":{"size":len(raw),"mimeType":mime,"text":raw.decode("utf-8", errors="replace")}},
            "cache":{},"timings":{"send":0,"wait":wait,"receive":0}})
    return {"log":{"version":"1.2","creator":{"name":"ProjectFlow isolated capture","version":"1"},"entries":entries}}


def docker(*args):
    return subprocess.check_output(["docker", *args], stderr=subprocess.DEVNULL, text=True, timeout=25).strip()


def summarize_alerts(raw):
    alerts = {}
    for site in raw.get("site", []):
        for alert in site.get("alerts", []):
            rule = str(alert.get("pluginid",""))
            risk = str(alert.get("riskcode",""))
            name = str(alert.get("name", alert.get("alert","")))
            if not re.fullmatch(r"[0-9]{1,8}",rule) or risk not in ("0","1","2","3"):
                raise ValueError("Unexpected scanner metadata fields")
            if not re.fullmatch(r"[A-Za-z0-9 .:/()_-]{1,100}",name):
                name = "Rule "+rule
            group = alerts.setdefault(rule, {"rule":rule,"severity_code":0,"name":name,
                                              "instances":0,"status":"UNVERIFIED"})
            group["severity_code"] = max(group["severity_code"], int(risk))
            group["instances"] += len(alert.get("instances", []))
    return list(alerts.values())


def main():
    os.umask(0o077)
    image = json.loads(docker("image", "inspect", IMAGE))[0]
    official = next(d for d in image["RepoDigests"] if d.startswith("ghcr.io/zaproxy/zaproxy@sha256:"))
    stamp = datetime.now(LOCAL)
    out = PRIVATE/"zap"/stamp.strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True, mode=0o700)
    har = out/"capture.har"
    har.write_text(json.dumps(capture()))
    # The parent directory stays private. Mode 0644 permits the isolated container's non-root user to import.
    har.chmod(0o644)
    container = docker("create","--network","none","--cap-drop","ALL","--security-opt","no-new-privileges",
                       "--memory","1g","--cpus","1",official,"zap.sh","-cmd","-autorun","/tmp/qa.yaml")
    try:
        config = json.loads(docker("inspect", container))[0]
        if (config["HostConfig"]["NetworkMode"]!="none" or config["HostConfig"]["PortBindings"]
                or config["Mounts"]):
            raise ValueError("ZAP isolation guard failed")
        docker("cp", str(har), container+":/tmp/qa.har")
        docker("cp",str(HERE/"offline-passive.yaml"),container+":/tmp/qa.yaml")
        with (out/"container.log").open("w") as sink:
            run = subprocess.run(["docker","start","-a",container],stdout=sink,stderr=subprocess.STDOUT,timeout=120)
        if run.returncode not in (0,2):
            raise RuntimeError("ZAP automation did not complete")
        report = out/"private-report.json"
        docker("cp",container+":/tmp/qa-zap.json",str(report))
        raw = json.loads(report.read_text())
        alerts = summarize_alerts(raw)
        result = {"recorded":stamp.isoformat(),"status":"PASS" if run.returncode == 0 else "COMPLETED_WITH_WARNINGS","image":official,
                  "version":str(raw.get("@version","unknown")),"captured_requests":len(PATHS),
                  "alert_types":len(alerts),"alerts":alerts}
        (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
        print(json.dumps(result,indent=2))
    finally:
        har.chmod(0o600)
        docker("rm","-f",container)


if __name__ == "__main__":
    try:
        main()
    except (OSError, subprocess.SubprocessError, ValueError, StopIteration, RuntimeError):
        sys.exit("Offline ZAP batch stopped. Private logs, if present, were retained.")
