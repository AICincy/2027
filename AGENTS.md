# Repository Guidelines

## Project Structure

The `ai_workspace/` package reports the active Python environment. Project metadata and Ruff settings live in `pyproject.toml`.

- Place application modules in `ai_workspace/`. Include `__init__.py` in new subpackages.
- Keep tests in `tests/` and small sample inputs in `tests/fixtures/`. Store runtime assets with the package that uses them.
- Keep `.venv/`, credentials, and local configuration out of commits. Record new dependencies in a project manifest so others can recreate the environment.

## Local Development

Run these commands from the repository root.

- `python3 -m venv .venv` creates the environment if it is missing. Use Python 3.14 or later.
- `source .venv/bin/activate` activates it in Bash.
- `python --version` checks the active interpreter. The existing environment uses Python 3.14.4.
- Follow the [development setup](README.md#develop) to install the pinned tools and the editable package. Update `requirements-dev.lock` when changing dependencies.
- `python -m pip install -e '.[dev]'` resolves the development dependencies without the lockfile.
- `python -m pip check` checks installed packages for dependency conflicts.
- `python -m ai_workspace` prints the Python version, environment type, and interpreter path. It runs from the repository root without an install.

## Coding Style

Follow PEP 8 with four spaces per indentation level. Use `snake_case` for modules, functions, and variables, `PascalCase` for classes, and `UPPER_CASE` for constants. Run `ruff check .` and `ruff format --check .` to check the code. Use `ruff format .` to apply formatting. Run `python -m mypy` to check types in the package and tests.

## Testing

Use Python’s built-in `unittest`. Keep `tests/__init__.py` so discovery can find the suite from the root. Name files `test_*.py` and methods after the behavior they check, such as `test_rejects_empty_input`.

Run `python -m unittest discover -v`. Cover normal and failure cases for new behavior. No coverage threshold is configured.

## Commits and Pull Requests

Use short, imperative subjects such as `Reject empty input`. Keep each commit focused on one change.

In pull requests, explain the problem and the change, link relevant issues, and include the commands you ran and their results. Add before-and-after examples for changes to visible output.
