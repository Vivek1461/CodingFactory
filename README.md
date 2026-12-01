# Code Task Factory

An automated pipeline that turns a real repository into validated, Harbor-format
feature-development tasks for evaluating AI coding systems.
Built for the Innodata AI Hackathon, Track 1.

- **Target repo:** [pallets/click](https://github.com/pallets/click) (Python, pytest)
- **Base release:** `8.5.1`
- **Base commit:** `cf19179e8e2fd54c601378cec9e0d21bb12b6fb1`
- **Task format:** Harbor `0.25.x`

## What a task contains

Each task lives in `tasks/<task-name>/`:

| Path | Purpose |
|---|---|
| `instruction.md` | The requirement. The only file the AI under test sees. |
| `task.toml` | Metadata, including `base_commit`. |
| `environment/Dockerfile` | Builds click at the base commit. |
| `solution/reference.patch` | Reference implementation (a git patch). |
| `solution/solve.sh` | Applies the patch (used by the oracle check). |
| `tests/` | Feature tests, `fail_to_pass.json`, `pass_to_pass.json`, `test.sh`, `grade.py`. |

## Setup (Windows PowerShell)

Requirements: Docker Desktop running (WSL 2 backend), Git, Python 3.11+.

```powershell
git clone https://github.com/Vivek1461/CodingFactory.git
cd CodingFactory

python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install "harbor==0.25.*" "click==8.5.1"

# Set your own key. Never commit it.
$env:ANTHROPIC_API_KEY = "<your key>"

# Line endings: keep shell scripts as LF
git config core.autocrlf input
```

If PowerShell blocks the activate script, run once:
`Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

Each new terminal needs `.\.venv\Scripts\Activate.ps1` and the API key set again.
If Harbor misbehaves on native Windows, use WSL2 (Ubuntu) with the Linux equivalents.

### Get click locally (not stored in this repo)

```powershell
git clone https://github.com/pallets/click.git repos\click
cd repos\click
git checkout cf19179e8e2fd54c601378cec9e0d21bb12b6fb1
```

Keep `repos/click` clean. Do not edit it. To build a solution, work in a copy
under `work/` and generate the patch with:
`git diff --output=<path>\reference.patch`

## Validate a task

Both checks must pass for every task:

```powershell
harbor lint tasks\click-bytesize-type
harbor run -p tasks\click-bytesize-type -a nop    -k 1 -o out\nop    --no-delete -y   # expected reward 0.0
harbor run -p tasks\click-bytesize-type -a oracle -k 1 -o out\oracle --no-delete -y   # expected reward 1.0
```

Reward rules: 0.0 if any regression test fails; 1.0 if all feature tests pass;
otherwise the share of passing feature tests.

## Repo layout

```
tasks/        Harbor task packages (one folder per task)
factory/      Pipeline code (to be added)
validation_evidence/   Committed logs from nop/oracle runs
repos/, work/, out/, .venv/   Local only, git-ignored
```

## Team workflow

- Do not push to `main` directly. Use a branch (`git switch -c feature/<name>`),
  push it, and open a pull request. The other person reviews before merging.
- Run `git pull` before starting work each day.
- Commit small and often, with clear messages.
- One owner per folder to avoid conflicts. Each task has its own folder.
- Shell scripts, patches, Python and JSON files must use LF line endings.
- Never commit API keys, `.env`, `.venv`, or the click clone.

## Hackathon requirements checklist

- [ ] 5 substantively different feature tasks (no bug fixes)
- [ ] Every task: nop = 0.0 and oracle = 1.0
- [ ] `base_commit` (40 characters) in every `task.toml`
- [ ] Features do not exist upstream
- [ ] Pipeline runs end to end from one command
- [ ] Validation evidence committed (logs, failures, manual fixes)
- [ ] Mutation testing (recommended)
- [ ] Technical explanation document (design, assumptions, models used, variation strategy)
- [ ] Video walkthrough
- [ ] All models and tools declared in the documentation

## Current status

| Item | Status |
|---|---|
| Task 1: `click-bytesize-type` | Files created, reference patch and validation runs pending |
| Tasks 2 to 5 | Not started |
| Pipeline (`factory/`) | Not started |

## Models and tools used

- Harbor 0.25.x, Docker, pytest 9.2.0
- Claude (Anthropic API): <declare exact model names here>

## Team

- <Name>: <area>
- <Name>: <area>
