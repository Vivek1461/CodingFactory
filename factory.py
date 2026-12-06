import os; os.environ.setdefault("PYTHONUTF8", "1")
import argparse
import json
import re
import shutil
import subprocess
import sys

from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def load_config(config_path):
    """Load and validate the factory configuration."""

    with open(config_path, "r", encoding="utf-8") as file:
        config = json.load(file)

    required = [
        "task_name",
        "task_path",
        "output_root",
        "attempts",
        "expected_rewards"
    ]

    for key in required:
        if key not in config:
            raise ValueError(f"Missing configuration field: {key}")

    return config


def find_reward_in_json(output_dir):
    """Look for a reward value in Harbor's JSON output files."""

    def search(data):
        if isinstance(data, dict):
            for key, value in data.items():
                if key.lower() == "reward":
                    try:
                        return float(value)
                    except (ValueError, TypeError):
                        pass

                result = search(value)
                if result is not None:
                    return result

        elif isinstance(data, list):
            for item in data:
                result = search(item)
                if result is not None:
                    return result

        return None

    for file_path in output_dir.rglob("*.json"):
        try:
            with open(file_path, "r", encoding="utf-8") as file:
                result = search(json.load(file))

            if result is not None:
                return result
        except (json.JSONDecodeError, OSError):
            continue

    return None


def extract_reward(output, output_dir):
    """Extract reward from terminal output or JSON reports."""

    match = re.search(
        r"reward\s*[:=]?\s*([0-9]+(?:\.[0-9]+)?)",
        output,
        re.IGNORECASE
    )

    if match:
        return float(match.group(1))

    return find_reward_in_json(output_dir)


def run_validation(agent, config, run_dir):
    """Execute a Harbor validation run."""

    output_dir = run_dir / agent
    log_path = run_dir / f"{agent}.log"

    command = [
        "harbor",
        "run",
        "-p", config["task_path"],
        "-a", agent,
        "-k", str(config["attempts"]),
        "-o", str(output_dir.relative_to(ROOT)),
        "--no-delete",
        "-y"
    ]

    print(f"\n{'=' * 50}")
    print(f"Running {agent.upper()} validation")
    print(f"{'=' * 50}")

    result = subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

    combined_output = result.stdout + "\n" + result.stderr

    print(combined_output)

    log_path.write_text(combined_output, encoding="utf-8")

    actual_reward = extract_reward(combined_output, output_dir)
    expected_reward = float(config["expected_rewards"][agent])

    passed = (
        result.returncode == 0
        and actual_reward is not None
        and abs(actual_reward - expected_reward) < 0.000001
    )

    return {
        "agent": agent,
        "command": " ".join(command),
        "exit_code": result.returncode,
        "expected_reward": expected_reward,
        "actual_reward": actual_reward,
        "passed": passed,
        "log_file": str(log_path.relative_to(ROOT))
    }


def main():
    parser = argparse.ArgumentParser(
        description="Code Task Factory - Prototype"
    )

    parser.add_argument(
        "--config",
        default="config/click-bytesize.json",
        help="Path to task configuration JSON"
    )

    args = parser.parse_args()

    if shutil.which("harbor") is None:
        print("ERROR: Harbor is not installed or not available in PATH.")
        sys.exit(1)

    config_path = (ROOT / args.config).resolve()

    if not config_path.is_file():
        print(f"ERROR: Configuration not found: {config_path}")
        sys.exit(1)

    try:
        config = load_config(config_path)
    except (ValueError, json.JSONDecodeError, OSError) as error:
        print(f"ERROR: Could not load configuration: {error}")
        sys.exit(1)

    task_path = (ROOT / config["task_path"]).resolve()

    if not task_path.is_dir():
        print(f"ERROR: Harbor task directory not found: {task_path}")
        sys.exit(1)

    if not (task_path / "task.toml").is_file():
        print("ERROR: task.toml is missing from the task directory.")
        sys.exit(1)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    run_dir = (
        ROOT
        / config["output_root"]
        / f"{config['task_name']}_{timestamp}"
    )

    run_dir.mkdir(parents=True, exist_ok=True)

    print("\nCODE TASK FACTORY - PROTOTYPE")
    print(f"Task: {config['task_name']}")
    print(f"Task directory: {task_path}")
    print(f"Output directory: {run_dir}")

    results = []

    for agent in ["nop", "oracle"]:
        try:
            result = run_validation(agent, config, run_dir)
            results.append(result)
        except OSError as error:
            print(f"ERROR running {agent}: {error}")
            results.append({
                "agent": agent,
                "passed": False,
                "error": str(error)
            })

    overall_passed = (
        len(results) == 2
        and all(result.get("passed", False) for result in results)
    )

    report = {
        "project": config.get("project_name", "Code Task Factory"),
        "task": config["task_name"],
        "timestamp": timestamp,
        "overall_status": "PASSED" if overall_passed else "FAILED",
        "validation_results": results
    }
    report_path = run_dir / "validation-report.json"

    report_path.write_text(
        json.dumps(report, indent=4),
        encoding="utf-8"
    )

    from factory_extras import enrich_report
    enrich_report(report_path, ROOT / config["task_path"])

    print("\n" + "=" * 50)
    print("FACTORY VALIDATION SUMMARY")
    print("=" * 50)
    for result in results:
        print(
            f"{result['agent'].upper()}: "
            f"{'PASSED' if result.get('passed') else 'FAILED'} "
            f"| Reward: {result.get('actual_reward', 'Not found')}"
        )

    print(f"\nOverall status: {report['overall_status']}")
    print(f"Report saved: {report_path.relative_to(ROOT)}")

    if not overall_passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
