import json
import pathlib
import sys


def read_passed(log_path):
    text = pathlib.Path(log_path).read_text(encoding="utf-8", errors="replace")
    passed = set()
    for line in text.split("\n"):
        line = line.rstrip("\r")
        if line.startswith("PASSED "):
            passed.add(line[len("PASSED "):].strip())
    return passed


def main(log_path, f2p_path, p2p_path, report_path=None):
    try:
        passed = read_passed(log_path)
        f2p = json.load(open(f2p_path, encoding="utf-8"))
        p2p = json.load(open(p2p_path, encoding="utf-8"))
    except Exception as exc:
        print(f"grade error: {exc}", file=sys.stderr)
        print(0.0)
        return

    missing_p2p = [t for t in p2p if t not in passed]
    missing_f2p = [t for t in f2p if t not in passed]

    if missing_p2p or not f2p:
        reward = 0.0
    else:
        reward = round((len(f2p) - len(missing_f2p)) / len(f2p), 4)

    if report_path:
        report = {
            "reward": reward,
            "passed_in_log": len(passed),
            "feature_total": len(f2p),
            "feature_missing": missing_f2p,
            "regression_total": len(p2p),
            "regression_missing": missing_p2p[:50],
        }
        pathlib.Path(report_path).write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(reward)


if __name__ == "__main__":
    main(*sys.argv[1:5])
