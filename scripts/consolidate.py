"""Summarize explicit current QA evidence without exporting raw traffic or secrets."""
import argparse
from datetime import datetime
from html import escape
import json
from pathlib import Path
import re
from xml.etree import ElementTree
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
PRIVATE = ROOT / "fixtures/.local"
JUNIT = ROOT / "automation/java-qa/target/surefire-reports"
JAVA = {
    "FrameworkUnitTest": "JUnit and Mockito framework unit",
    "SeleniumRegressionTest": "Selenium browser",
    "ApiRegressionTest": "REST Assured",
    "DatabaseIntegrityTest": "PostgreSQL JDBC",
}
STATUSES = ("PASS", "FAIL", "SKIPPED", "BLOCKED", "NOT RUN")
PROFILE = {"baseline": "Baseline", "load": "Small load", "sustained": "Short sustained"}


def read_json(path):
    return json.loads(path.read_text())


LOCAL = ZoneInfo("Asia/Colombo")


def instant(value):
    return datetime.fromisoformat(value).astimezone(LOCAL).isoformat(timespec="seconds")


def file_time(path):
    return datetime.fromtimestamp(path.stat().st_mtime, LOCAL).isoformat(timespec="seconds")


def counts(rows):
    result = dict.fromkeys(STATUSES, 0)
    for row in rows:
        status = row["status"]
        if status not in result:
            raise ValueError("Unexpected source result status")
        result[status] += 1
    return result


def java_result(name):
    path = JUNIT / f"TEST-qa.{name}.xml"
    suite = ElementTree.parse(path).getroot()
    total, failures, errors, skipped = (int(suite.attrib[k]) for k in ("tests", "failures", "errors", "skipped"))
    if min(total, failures, errors, skipped, total-failures-errors-skipped) < 0:
        raise ValueError("Invalid JUnit suite counters")
    return {"date":file_time(path), "counts":{
        "PASS":total-failures-errors-skipped, "FAIL":failures+errors, "SKIPPED":skipped, "BLOCKED":0, "NOT RUN":0,
    }}


def latest(folder, basename):
    matches = sorted((PRIVATE/folder).glob(f"*/{basename}"))
    if not matches:
        return None
    return matches[-1]


def data_from_local():
    suites = []
    for name, label in JAVA.items():
        suites.append((label, java_result(name)))
    for folder, key, label in (
        ("playwright","results","Playwright browser and GET"),
        ("newman","checks","Newman requests"),
        ("security","checks","Standalone defensive controls"),
    ):
        path = latest(folder,"results.json")
        if path is None:
            raise FileNotFoundError(f"No current {folder} evidence")
        data = read_json(path)
        stamp = data.get("started") or data.get("recorded")
        suites.append((label, {"date":instant(stamp) if stamp else file_time(path), "counts":counts(data[key])}))
    path = latest("jmeter","summary.json")
    perf = read_json(path) if path else {"started":None,"stages":[]}
    if perf["stages"]:
        suites.append(("JMeter benchmark stages", {"date":instant(perf["started"]), "counts":counts(perf["stages"])}))
    return suites, perf


def as_rows(suites):
    return [[label, row["date"], *(str(row["counts"][status]) for status in STATUSES)] for label,row in suites]


def table(headers, rows, html):
    if html:
        row = lambda cells, tag: "<tr>"+ "".join(f"<{tag}>{escape(str(x))}</{tag}>" for x in cells)+"</tr>"
        return "<table><thead>"+row(headers,"th")+"</thead><tbody>"+ "".join(row(cells,"td") for cells in rows)+"</tbody></table>"
    escape_md = lambda value: str(value).replace("|", "&#124;").replace("\n", " ")
    line = lambda cells: "| "+" | ".join(escape_md(x) for x in cells)+" |"
    return "\n".join([line(headers), line(["---"]*len(headers)), *(line(row) for row in rows)])


def notes_from_catalog():
    requirements = [line for line in (ROOT/"docs/requirements-traceability.md").read_text().splitlines() if line.startswith("| REQ-")]
    full = sum("| Full ·" in row for row in requirements)
    partial = sum("| Partial ·" in row for row in requirements)
    manual = re.findall(r"^\| Execution status \| (PASS|FAIL|BLOCKED|NOT RUN)(?:[^|]*) \|$",
        "\n".join(p.read_text() for p in (ROOT/"manual-testing/test-cases").glob("*.md")), re.M)
    defects = re.findall(r"^\| (?:DEF|BUG)-[A-Z0-9-]+ \|", (ROOT/"manual-testing/bug-reports/defect-register.md").read_text(), re.M)
    return [
        f"Catalog: {len(requirements)} requirements, {full} full and {partial} partial automated mappings.",
        f"Human cases: {manual.count('PASS')} PASS, {manual.count('FAIL')} FAIL, "
        f"{manual.count('BLOCKED')} BLOCKED and {manual.count('NOT RUN')} NOT RUN.",
        f"Confirmed product defects in the register: {len(defects)}.",
        "Application invitation email delivery and genuine expired-token verification remain BLOCKED.",
    ]


def generate(output, suites, perf, ci):
    output.mkdir(parents=True, exist_ok=True)
    rows = as_rows(suites)
    title = "ProjectFlow QA consolidation"
    notes = notes_from_catalog()
    environment = ("Database-free CI validation. Live integration, security, and benchmarks are outside this report."
                   if ci else "Local isolated ProjectFlow runtime on ports 53000, 58080, 58000 and 58025.")
    limitations = ("Catalog coverage and human totals come from the repository. They are separate from this CI run. "
                   "No live suite was selected." if ci else
                   "Each suite uses its latest selected local artifact, with its own timestamp. Earlier runs remain "
                   "in the archived batch reports. Counts overlap across frameworks and are not unique requirement totals.")
    security = "No security execution in this CI report."
    if not ci:
        scan = latest("zap","summary.json")
        if scan:
            findings = read_json(scan)
            security = f"Offline ZAP passive analysis reported {int(findings['alert_types'])} candidate alert types. No vulnerability was confirmed."
        else:
            security = "ZAP passive analysis was not run. No vulnerability was confirmed by the standalone defensive checks."
    metric_rows = []
    for stage in perf["stages"]:
        m = stage["observed"]
        metric_rows.append([PROFILE[stage["stage"]], int(stage["users"]), int(m["samples"]),
            float(m["mean_ms"]), float(m["median_ms"]), int(m["p90_ms"]), int(m["p95_ms"]),
            int(m["p99_ms"]), float(m["throughput_per_second"]), float(m["error_rate_percent"])])
    heads = ["Suite", "Evidence time (Asia/Colombo)", *STATUSES]
    perf_heads = ["Stage","Users","Samples","Mean ms","Median ms","P90 ms","P95 ms","P99 ms","Requests/s","Error %"]
    metric_note = "Local benchmark observations. Production capacity and service-level guarantees are outside the benchmark."
    if not metric_rows:
        metric_note = "No performance run included."
    md = [f"# {title}", environment, limitations, "## Suite results", table(heads,rows,False),
          "## Coverage and defects", "\n".join("- "+x for x in notes), "## Security", security, "## Performance"]
    if metric_rows:
        md.append(table(perf_heads,metric_rows,False))
    md.append(metric_note)
    (output/"summary.md").write_text("\n\n".join(md)+"\n")
    styles = ("body{font:16px system-ui,sans-serif;max-width:1100px;margin:3rem auto;padding:0 1rem;"
        "color:#162635;background:#f3f7fa}main{background:white;padding:2rem;border-radius:16px}"
        "table{border-collapse:collapse;width:100%;font-size:.9rem}td,th{text-align:left;padding:.65rem;"
        "border-bottom:1px solid #d6e0e8}th{background:#e9f1f8}h1{margin-top:0}.scroll{overflow-x:auto}")
    content = f"<h1>{title}</h1><p>{escape(environment)}</p><p>{escape(limitations)}</p><h2>Suite results</h2>"
    content += '<div class="scroll">'+table(heads,rows,True)+"</div><h2>Coverage and defects</h2><ul>"
    content += "".join(f"<li>{escape(item)}</li>" for item in notes)+"</ul>"
    content += f"<h2>Security</h2><p>{escape(security)}</p><h2>Performance</h2>"
    if metric_rows:
        content += '<div class="scroll">'+table(perf_heads,metric_rows,True)+"</div>"
    content += f"<p>{escape(metric_note)}</p>"
    (output/"index.html").write_text("<!doctype html><html lang='en'><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        f"<title>{title}</title><style>{styles}</style><main>{content}</main></html>\n")
    print(f"Generated sanitized report for {len(rows)} suites.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--local", action="store_true")
    group.add_argument("--unit-only", action="store_true")
    group.add_argument("--ci-unit", type=Path)
    parser.add_argument("--output", required=True, type=Path)
    settings = parser.parse_args()
    if settings.unit_only:
        settings.output.mkdir(parents=True, exist_ok=True)
        (settings.output/"unit.json").write_text(json.dumps(java_result("FrameworkUnitTest"))+"\n")
    elif settings.ci_unit:
        raw = read_json(settings.ci_unit)
        unit = {"date":instant(raw["date"]), "counts":{k:int(raw["counts"][k]) for k in STATUSES}}
        if any(x < 0 for x in unit["counts"].values()):
            raise ValueError("Invalid CI counters")
        generate(settings.output, [(JAVA["FrameworkUnitTest"],unit)], {"stages":[]}, True)
    else:
        selected, benchmark = data_from_local()
        generate(settings.output, selected, benchmark, False)
