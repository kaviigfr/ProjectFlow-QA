"""Run fixed, bounded JMeter profiles using one approved local Auth session."""

import csv
from datetime import datetime
import importlib.util
import json
import math
import os
from pathlib import Path
import statistics
import subprocess
import tempfile
import time
import sys
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("disposable_harness", HERE.parents[1] / "fixtures" / "disposable-batch.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
PROFILES = (("baseline", 1, 1, 13), ("load", 3, 3, 18), ("sustained", 5, 5, 24))
LOCAL = ZoneInfo("Asia/Colombo")


def measurements(file):
    if not file.exists():
        return []
    with file.open() as stream:
        return [row for row in csv.DictReader(stream)
                if (row.get("elapsed") or "").isdigit() and row.get("success") in ("true", "false")]


def resources():
    result = {}
    for port, label in ((53000, "frontend"), (58080, "backend")):
        pids = subprocess.check_output(["lsof", "-tiTCP:" + str(port), "-sTCP:LISTEN"], text=True).splitlines()
        h.require(len(pids) == 1, "Isolated listener changed during load.")
        result[label] = pids[0]
    return result


def monitor(pids):
    observations = {}
    for name, pid in pids.items():
        cpu, rss = subprocess.check_output(["ps", "-p", pid, "-o", "pcpu=,rss="], text=True).split()
        observations[name] = {"cpu_percent": float(cpu), "rss_mib": round(int(rss)/1024, 1)}
    return observations


def calculate(rows):
    if not rows:
        return {}
    latency = sorted(int(x["elapsed"]) for x in rows)
    percentile = lambda p: latency[max(0, math.ceil(len(latency)*p)-1)]
    errors = sum(row["success"] == "false" for row in rows)
    start = min(int(row["timeStamp"]) for row in rows)
    end = max(int(row["timeStamp"])+int(row["elapsed"]) for row in rows)
    return {"samples": len(rows), "mean_ms": round(statistics.mean(latency), 2),
            "median_ms": statistics.median(latency), "p90_ms": percentile(.9),
            "p95_ms": percentile(.95), "p99_ms": percentile(.99),
            "throughput_per_second": round(len(rows)/max(.001,(end-start)/1000), 2),
            "errors": errors, "error_rate_percent": round(100*errors/len(rows), 2),
            "endpoints": sorted({x["label"] for x in rows})}


def execute_stage(jmeter, output, properties, definition, pids):
    name, users, ramp, seconds = definition
    samples = output / (name + ".jtl")
    command = [jmeter, "-n", "-t", str(HERE/"projectflow-readonly.jmx"), "-q", str(properties),
               "-l", str(samples), "-j", str(output/(name+".log")),
               f"-Jqa.users={users}", f"-Jqa.ramp={ramp}", f"-Jqa.seconds={seconds}",
               "-Jjmeter.save.saveservice.output_format=csv", "-Jjmeter.save.saveservice.autoflush=true",
               "-Jjmeter.save.saveservice.url=false", "-Jjmeter.save.saveservice.response_data=false",
               "-Jjmeter.save.saveservice.requestHeaders=false", "-Jjmeter.save.saveservice.responseHeaders=false"]
    start = time.monotonic()
    initial = monitor(pids)
    peak = {name:dict(value) for name,value in initial.items()}
    failures = resource_hits = health_errors = 0
    stop_reason = None
    with (output/(name+".console")).open("w") as sink:
        process = subprocess.Popen(command, stdout=sink, stderr=subprocess.STDOUT)
        try:
            while process.poll() is None:
                time.sleep(2)
                if process.poll() is not None:
                    break
                current = monitor(pids)
                for service, values in current.items():
                    for key, value in values.items():
                        peak[service][key] = max(peak[service][key], value)
                high = any(values["cpu_percent"] > 180 or values["rss_mib"] > initial[service]["rss_mib"]+256
                           for service,values in current.items())
                resource_hits = resource_hits+1 if high else 0
                try:
                    status, data, _ = h.req(h.API, "/actuator/health")
                    healthy = status == 200 and isinstance(data, dict) and data.get("status") == "UP"
                except OSError:
                    healthy = False
                health_errors = 0 if healthy else health_errors+1
                observed = measurements(samples)
                failures = failures+1 if len(observed)>=3 and all(x["success"]=="false" for x in observed[-3:]) else 0
                if resource_hits>=2 or health_errors>=2 or failures>=2 or time.monotonic()-start>seconds+25:
                    stop_reason = "Resource, health, sustained sample errors, or time guard tripped."
                    break
        finally:
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait()
    observed = calculate(measurements(samples))
    result = {"stage":name, "users":users, "ramp_seconds":ramp, "configured_seconds":seconds,
              "pacing_ms":1000, "observed":observed, "resource_start":initial, "resource_peak":peak,
              "stop_reason":stop_reason, "exit_code":process.returncode}
    completed = (process.returncode==0 and not stop_reason
                 and observed.get("samples",0)>0 and len(observed.get("endpoints",[]))==6
                 and observed.get("errors")==0)
    result["status"] = "PASS" if completed else "FAIL"
    return result


def main():
    os.umask(0o077)
    jmeter = os.environ.get("QA_JMETER")
    h.require(bool(jmeter) and os.access(jmeter, os.X_OK), "Set QA_JMETER to an installed local JMeter executable.")
    h.preflight()
    pids = resources()
    journal = json.loads((h.PRIVATE/"pfqa-202611270001.json").read_text())["records"]
    account = json.loads((h.PRIVATE/"pfqa-202611270001-credentials.json").read_text())["member-a1"]
    token = h.login(account)
    started = datetime.now(LOCAL)
    output = h.PRIVATE/"jmeter"/started.strftime("%Y%m%d-%H%M%S")
    output.mkdir(parents=True, mode=0o700)
    results = {"started":started.isoformat(), "stages":[]}
    with tempfile.NamedTemporaryFile(mode="w", dir=output, suffix=".properties") as props:
        props.write("qa.token="+token+"\n")
        for key, value in (("org","org-a"),("project","a1"),("task","a1-t1"),("sprint","a1-s1")):
            props.write("qa."+key+"="+str(h.UUID(journal[value]))+"\n")
        props.flush()
        for profile in PROFILES:
            outcome = execute_stage(jmeter, output, Path(props.name), profile, pids)
            results["stages"].append(outcome)
            (output/"summary.json").write_text(json.dumps(results, indent=2)+"\n")
            print(json.dumps(outcome), flush=True)
            if outcome["status"] != "PASS":
                sys.exit(1)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, h.Stop):
        sys.exit("Benchmark setup or monitoring stopped. Private logs are retained.")
