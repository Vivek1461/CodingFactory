"""v0.2 extras: repository/task analyzer + enriched validation report."""
import argparse
import json
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent

REQUIRED = [
    "instruction.md", "task.toml", "environment/Dockerfile",
    "solution/reference.patch", "solution/solve.sh",
    "tests/test.sh", "tests/grade.py",
    "tests/fail_to_pass.json", "tests/pass_to_pass.json",
]


def _count(path):
    try:
        return len(json.loads(path.read_text(encoding="utf-8-sig")))
    except Exception:
        return None


def analyze_task(task_dir):
    task_dir = Path(task_dir)
    checks = []

    def check(name, ok, detail=""):
        checks.append({"check": name, "passed": bool(ok), "detail": detail})

    check("task directory exists", task_dir.is_dir(), str(task_dir))
    if not task_dir.is_dir():
        return {"ok": False, "checks": checks, "metadata": {}, "test_counts": {}}

    for rel in REQUIRED:
        check(f"file present: {rel}", (task_dir / rel).is_file())

    meta = {}
    try:
        toml = tomllib.loads((task_dir / "task.toml").read_text(encoding="utf-8"))
        m = toml.get("metadata", {})
        meta = {
            "task_name": toml.get("task", {}).get("name"),
            "version": toml.get("task", {}).get("version"),
            "repository": m.get("repository"),
            "repo_tag": m.get("repo_tag"),
            "base_commit": m.get("base_commit"),
            "task_type": m.get("task_type"),
            "difficulty": m.get("difficulty"),
        }
    except Exception as exc:
        check("task.toml parses", False, str(exc))

    commit = meta.get("base_commit") or ""
    check("base_commit is 40-char hex", re.fullmatch(r"[0-9a-f]{40}", commit))
    check("repository url set", bool(meta.get("repository")))

    docker = task_dir / "environment" / "Dockerfile"
    if docker.is_file():
        check("Dockerfile pins base_commit", commit in docker.read_text(encoding="utf-8", errors="ignore"))

    f2p = _count(task_dir / "tests" / "fail_to_pass.json")
    p2p = _count(task_dir / "tests" / "pass_to_pass.json")
    check("fail_to_pass is not empty", bool(f2p), f"count={f2p}")
    check("pass_to_pass is not empty", bool(p2p), f"count={p2p}")

    return {
        "ok": all(c["passed"] for c in checks),
        "checks": checks,
        "metadata": meta,
        "test_counts": {"feature_tests": f2p, "regression_tests": p2p},
    }


def enrich_report(report_path, task_dir):
    report_path = Path(report_path)
    report = json.loads(report_path.read_text(encoding="utf-8"))
    a = analyze_task(task_dir)
    report["task_metadata"] = a["metadata"]
    report["test_counts"] = a["test_counts"]
    report["repository_analysis"] = {"ok": a["ok"], "checks": a["checks"]}
    report["exit_codes"] = {r["agent"]: r.get("exit_code") for r in report.get("validation_results", [])}
    report["rewards"] = {r["agent"]: r.get("actual_reward") for r in report.get("validation_results", [])}
    report_path.write_text(json.dumps(report, indent=4), encoding="utf-8")
    return report


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Analyze a task and enrich its latest report")
    ap.add_argument("--config", required=True)
    args = ap.parse_args()
    cfg = json.loads(Path(args.config).read_text(encoding="utf-8-sig"))
    task_dir = ROOT / cfg["task_path"]
    a = analyze_task(task_dir)
    for c in a["checks"]:
        print(("PASS " if c["passed"] else "FAIL ") + c["check"], c["detail"])
    runs = sorted((ROOT / cfg["output_root"]).glob(f"{cfg['task_name']}_*"))
    if runs and (runs[-1] / "validation-report.json").is_file():
        enrich_report(runs[-1] / "validation-report.json", task_dir)
        print("Enriched:", runs[-1] / "validation-report.json")