"""Verify this audit's local references and preserved inputs; no app/build changes.

Run: python reports/audits/20261026-google-play-readiness/verify_audit.py
Writes only validation.json beside this file. Does not rerun application tests.
"""
from pathlib import Path
import collections
import hashlib
import json
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
evidence = json.loads((HERE / "evidence.json").read_text(encoding="utf-8"))
report = (HERE / "README.md").read_text(encoding="utf-8")
checks = []


def check(name, passed, details):
    checks.append({"name": name, "passed": bool(passed), "details": details})


changed = []
for item in evidence["inventory"] + evidence["supporting_artifacts"]:
    path = ROOT / item["path"]
    if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
        changed.append(item["path"])
check("inventoried_inputs_unchanged", not changed, changed)
build_comparison = evidence["build_source_comparison"]
check("current_sources_match_existing_build_evidence",
      len(build_comparison) == 66 and all(x["matches"] for x in build_comparison),
      {"files": len(build_comparison), "mismatches": [x for x in build_comparison if not x["matches"]]})
apk = ROOT / evidence["apk"]["path"]
check("apk_sha256", hashlib.sha256(apk.read_bytes()).hexdigest() == evidence["apk"]["sha256"], evidence["apk"]["sha256"])
findings = re.findall(r"^### (GP-\d+) — (Blocker|High|Medium|Low|Not Verified) — (.+)$", report, re.M)
counts = dict(collections.Counter(x[1] for x in findings))
check("unique_findings_and_counts", len(findings) == len({x[0] for x in findings}) == 18 and counts == {
    "Blocker": 3, "High": 4, "Medium": 5, "Low": 1, "Not Verified": 5}, counts)
missing = []
for target in re.findall(r"\]\(([^)]+)\)", report):
    if target.startswith(("https://", "http://", "#")):
        continue
    if not (HERE / target.split("#", 1)[0]).exists():
        missing.append(target)
check("internal_markdown_links", not missing, missing)
check("apk_zipalign_static_16kb", evidence["commands"]["zipalign_16kb"].get("exit_code") == 0,
      "Recorded read-only command result; runtime/AAB not verified")
check("native_load_alignment_static", all(
    segment["align_at_least_16kb"] and segment["congruent_16kb"]
    for lib in evidence["native_libraries"] for segment in lib["load_segments"]),
      {"libraries": len(evidence["native_libraries"]), "scope": "static PT_LOAD; not runtime certification"})
result = {"status": "PASS" if all(x["passed"] for x in checks) else "FAIL",
          "checks": checks,
          "limitations": "Audit consistency only; not policy approval, new app tests or release readiness approval."}
(HERE / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, ensure_ascii=False, indent=2))
raise SystemExit(0 if result["status"] == "PASS" else 1)
