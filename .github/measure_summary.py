import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

for name in sys.argv[1:]:
    d = Path(name)
    data = json.loads((d / "coverage.json").read_bytes())
    files = sorted(data["files"])
    t = data["totals"]
    odd = [f for f in files if not f.startswith("pipenv/") or f.startswith(("pipenv/vendor/", "pipenv/patched/"))]
    print(name, "covered", t["covered_lines"], "of", t["num_statements"], f"{t['percent_covered']:.2f}%",
          "files", len(files), "seconds", (d / "seconds.txt").read_text().strip(),
          "pytest exit", (d / "status.txt").read_text().strip(), "outside:", odd,
          "leftover:", (d / "leftover.txt").read_text().split())
    r = data["files"]["pipenv/routines/requirements.py"]["summary"]
    print("  requirements.py", r["covered_lines"], "of", r["num_statements"])

    suite = ET.parse(d / "junit.xml").find("testsuite")
    print("  tests", {k: suite.attrib[k] for k in ("tests", "failures", "errors", "skipped")})
    if (d / "status.txt").read_text().strip() != "0":
        sys.exit("pytest failed: these numbers are not comparable")
