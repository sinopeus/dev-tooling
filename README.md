# dev-tooling

Small, repeatable Python data science project for a 60-minute Community of Practice live demo.

This repo is intentionally in a "starter" state: `src/churn_demo/features.py` has import,
lint, and formatting issues so participants can see the before/after effect of Ruff. The
training code and tests are still functional before cleanup.

## Session Agenda

- 0-10 min: Why Python environments drift across laptops and CI.
- 10-25 min: Use `uv sync` to create a fast, locked, repeatable environment.
- 25-40 min: Run a tiny churn model and tests from the managed environment.
- 40-55 min: Use Ruff to remove lint, import sorting, and formatting review noise.
- 55-60 min: Recap the repeatable workflow and CI checks.

## Live Demo Commands

Run these commands from the repo root.

```bash
# SHOW: uv gives everyone the same project workflow without activating a venv by hand.
uv --version
make setup

# SHOW: pre-commit installs the same local guardrails into git.
make hooks
```

```bash
# SHOW: tests and app commands run inside the uv-managed environment.
make test
make train
```

```bash
# SHOW: this first lint run is expected to fail in the starter state.
# Point out unused imports, import sorting, and modernization findings in features.py.
make lint
```

```bash
# SHOW: Ruff can remove much of the noise automatically.
make fix

# SHOW: Ruff format gives one consistent code style without debating whitespace in review.
make format

# SHOW: after fixes, the quality checks are quiet.
make lint
uv run ruff format --check .
make test
make train

# SHOW: pre-commit runs the repeatable local checks in one command.
make pre-commit
```

```bash
# SHOW: the lockfile captures the resolved environment for teammates and CI.
uv lock --check
```

Optional commands if you want to inspect what changed during the demo:

```bash
# SHOW: review the mechanical Ruff changes rather than discussing them in pull requests.
git diff
```

```bash
# SHOW: open the small notebook with the same dependencies.
uv run jupyter lab notebooks/exploration.ipynb
```

## Expected Outcomes

By the end of the demo, participants should be able to:

- Explain how `pyproject.toml` and `uv.lock` make Python dependencies reproducible.
- Run project commands with `uv run` without manually activating a virtual environment.
- Use `ruff check` for linting, import sorting, and modernization checks.
- Use `ruff check --fix` and `ruff format` to reduce review noise.
- Install and run pre-commit hooks for the same local checks before commits.
- Repeat the same checks locally and in GitHub Actions.

## Run It Again Later

From a fresh clone:

```bash
git clone <your-repo-url>
cd dev-tooling
make setup
make hooks
make test
make train
make lint      # expected to fail before the Ruff cleanup step
make fix
make format
make lint
uv run ruff format --check .
make pre-commit
```

The GitHub Actions workflow runs the same core checks:

- `uv sync --locked`
- `uv run pre-commit run --all-files`

The pre-commit hook suite runs:

- `uv lock --check`
- `uv run pytest`
- `uv run ruff check`
- `uv run ruff format --check`

Because this training repo starts with deliberate Ruff findings, the pre-commit and CI quality
steps are expected to fail until the demo cleanup commands have been run and committed.

## Troubleshooting uv Installation

First check whether `uv` is already installed:

```bash
uv --version
```

If the command is missing, install `uv` with one of these options:

```bash
# macOS or Linux standalone installer
curl -LsSf https://astral.sh/uv/install.sh | sh
```

```powershell
# Windows PowerShell standalone installer
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
# macOS with Homebrew
brew install uv
```

Common fixes:

- Restart the terminal after installation so the updated `PATH` is loaded.
- Run `uv python install 3.11` if your machine does not already have a compatible Python.
- Use `uv cache clean` if a local cache is corrupted.
- Behind a corporate proxy, configure the proxy settings used by your shell before running
  `uv sync`.
- If `make` is unavailable on Windows, run the command on the right side of the Makefile
  target directly, for example `uv run pytest`.

## Project Layout

```text
.
├── data/sample_customers.csv
├── notebooks/exploration.ipynb
├── src/churn_demo/
│   ├── __init__.py
│   ├── features.py
│   └── train.py
└── tests/test_features.py
```
