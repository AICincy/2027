# 2027

Use the AI workspace CLI to check which Python interpreter will run your code
before installing a package or starting an experiment. The command uses the
standard library and runs locally. It requires Python 3.14 or later.

## Run from the repository

From the project root, run `python3 -m ai_workspace` without installing anything.
For example, after activating a virtual environment you might see

```text
Python 3.14.4 (virtual environment)
/home/alex/Projects/AI/.venv/bin/python3
```

The first line reports `virtual` when Python's active prefix differs from its
base prefix. Otherwise it reports `base`. The second line shows the executable.
If you expected a different interpreter, run `.venv/bin/python -m ai_workspace`
to check the project's environment directly.

Use `-h` or `--help` for help. Unknown options print an error and exit with code 2.

## Develop

Run these commands in Bash from the repository root. Skip the first command
if you already have a Python 3.14 virtual environment in `.venv`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.lock
python -m pip install --no-index --no-build-isolation -e '.[dev]'
python -m pip check
```

The lockfile pins the build and development tools for Python 3.14 on Linux.
The editable install uses those tools so changes to the source take effect
immediately. For a fresh resolution on another platform, use
`python -m pip install -e '.[dev]'` instead of the two install commands.

### Run the checks

```bash
ruff check .
ruff format --check .
python -m mypy
python -m unittest discover -v
```

[GitHub Actions](.github/workflows/checks.yml) runs these checks on pushes and
pull requests. It also builds and installs the package and runs the CLI with
`python -I` so the checkout cannot hide missing files in the installation.

### Refresh the lockfile

Edit dependency ranges in [pyproject.toml](pyproject.toml) first. In a **fresh**
Python 3.14 virtual environment on Linux, run

```bash
python -m pip install 'setuptools>=78' -e '.[dev]'
python -m pip check
python -m pip freeze --all --exclude pip --exclude-editable > requirements-dev.lock
```

Review the changed pins and run the checks before committing the update.

## Extend the workspace

- Start with [the CLI](ai_workspace/__main__.py) and [its tests](tests/test_cli.py).
  Setuptools discovers subpackages under `ai_workspace/` that have an `__init__.py`.
- The CLI currently needs no credentials and does not read `.env`. Document
  future settings in [.env.example](.env.example) with empty or example values.
- When you add a model integration, keep provider-specific code in
  `ai_workspace/providers/` and use small, offline examples in `tests/fixtures/`.
  See [AGENTS.md](AGENTS.md) for contribution guidelines.
