# AGENTS.md

## Overview

{{ cookiecutter.project_name }}: {{ cookiecutter.project_description }}

Python package managed with [uv](https://docs.astral.sh/uv/). Requires Python >=3.10.

## Commands

Run everything through `make` or `uv run`. Never use bare `python` or `pip`.

- `make install`: create the virtual environment (`uv sync`) and install pre-commit hooks.
- `make check`: lock file check, pre-commit (ruff lint and format), {{ cookiecutter.type_checker }}{% if cookiecutter.deptry == "y" %}, deptry{% endif %}.
- `make test`: run pytest.
{%- if cookiecutter.docs_tool in ["mkdocs", "zensical"] %}
- `make docs-test`: build the docs and fail on warnings.
- `make docs`: build and serve the docs locally.
{%- endif %}

Dependencies: change them with `uv add <pkg>` (`uv add --dev <pkg>` for dev tools) or by editing `pyproject.toml`, then run `uv sync`. Never edit `uv.lock` by hand.

## Project structure

- `{% if cookiecutter.layout == "src" %}src/{% endif %}{{ cookiecutter.project_slug }}/`: package source.
- `tests/`: pytest tests.
{%- if cookiecutter.docs_tool in ["mkdocs", "zensical"] %}
- `docs/`: documentation sources ({{ cookiecutter.docs_tool }}).
{%- endif %}
- `pyproject.toml`: dependencies and tool configuration.

## Code style and tooling

- Lint and format with ruff (line length 120). Config is in `pyproject.toml`; do not silence rules without a reason.
- Type check with {{ cookiecutter.type_checker }}. New code needs type annotations.
{%- if cookiecutter.deptry == "y" %}
- `deptry` fails on unused or missing dependencies. Declare every import in `pyproject.toml`.
{%- endif %}
- Tests live in `tests/` and use pytest.
{%- if cookiecutter.codecov == "y" %} Coverage is collected with `pytest-cov` and uploaded to Codecov in CI.{% endif %}

## Definition of done

Before reporting work as complete, run `make check` and `make test`. Report any check you did not run, and why.

## Safety rules

- Never commit secrets or `.env` files.
- Do not rewrite git history (no force push, no amending pushed commits).
- Do not delete files or run destructive clean targets unless asked.

## Keep this file current

Update `AGENTS.md` in the same change that alters a command or convention described here.
