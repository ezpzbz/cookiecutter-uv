<p align="center">
  <img width="600" src="https://raw.githubusercontent.com/osprey-oss/cookiecutter-uv/main/docs/static/cookiecutter.svg">
</p style = "margin-bottom: 2rem;">

---

[![Build status](https://img.shields.io/github/actions/workflow/status/osprey-oss/cookiecutter-uv/main.yml?branch=main)](https://github.com/osprey-oss/cookiecutter-uv/actions/workflows/main.yml?query=branch%3Amain)
[![Supported Python versions](https://img.shields.io/badge/python-_3.10_%7C_3.11_%7C_3.12_%7C_3.13_%7C_3.14-blue?labelColor=grey&color=blue)](https://github.com/osprey-oss/cookiecutter-uv/blob/main/pyproject.toml)
[![Docs](https://img.shields.io/badge/docs-gh--pages-blue)](https://fpgmaas.github.io/cookiecutter-uv/)
[![License](https://img.shields.io/github/license/osprey-oss/cookiecutter-uv)](https://img.shields.io/github/license/osprey-oss/cookiecutter-uv)

This is a modern Cookiecutter template that can be used to initiate a Python project with all the necessary tools for development, testing, and deployment. It supports the following features:

- [uv](https://docs.astral.sh/uv/) for dependency management
- Supports both [src and flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/).
- CI/CD with [GitHub Actions](https://github.com/features/actions)
- Pre-commit hooks with [pre-commit](https://pre-commit.com/)
- Code quality with [ruff](https://github.com/charliermarsh/ruff), [mypy](https://mypy.readthedocs.io/en/stable/)/[ty](https://docs.astral.sh/ty/) and [deptry](https://github.com/fpgmaas/deptry/).
- Publishing to [PyPI](https://pypi.org) by creating a new release on GitHub
- Testing and coverage with [pytest](https://docs.pytest.org/en/7.1.x/) and [codecov](https://about.codecov.io/)
- Documentation with [MkDocs](https://www.mkdocs.org/) or [Zensical](https://zensical.org)
- Compatibility testing for multiple versions of Python with [tox-uv](https://github.com/tox-dev/tox-uv)
- Containerization with [Docker](https://www.docker.com/) or [Podman](https://podman.io/)
- Development environment with [VSCode devcontainers](https://code.visualstudio.com/docs/devcontainers/containers)

---

<p align="center">
  <a href="https://osprey-oss.github.io/cookiecutter-uv/">Documentation</a> - <a href="https://github.com/osprey-oss/cookiecutter-uv-example">Example</a>
</p>

---

## This is a personal fork

Fork of [osprey-oss/cookiecutter-uv](https://github.com/osprey-oss/cookiecutter-uv) (originally `fpgmaas/cookiecutter-uv`). Upstream features and options are all still available. Differences:

- Author, email and GitHub handle are preset in `cookiecutter.json`.
- Preferred choice is first in each list (the cookiecutter default): `src` layout, `ty`, no docs tool, MIT, no PyPI publishing, no codecov, no Dockerfile, no devcontainer, deptry and GitHub Actions on.
- `project_description` defaults to a TODO placeholder.

### Generate a project

```bash
# interactive, my defaults already preselected
uvx cookiecutter https://github.com/ezpzbz/cookiecutter-uv.git

# non-interactive, only the project name
uvx cookiecutter https://github.com/ezpzbz/cookiecutter-uv.git --no-input project_name=my-new-thing
```

Optional shell helper:

```bash
newpy() { uvx cookiecutter https://github.com/ezpzbz/cookiecutter-uv.git --no-input project_name="$1"; }
```

The post-generation hook runs `git init -b main`, `uv sync`, `pre-commit install` and makes a first commit. Each step fails soft and nothing is pushed. Set `COOKIECUTTER_SKIP_POST=1` to skip all of it.

### Per-machine overrides

`~/.cookiecutterrc` overrides `cookiecutter.json`, so the JSON can stay generic if the fork is ever shared:

```yaml
default_context:
  author: "..."
  email: "..."
```

### Pulling upstream changes

```bash
git remote add upstream https://github.com/osprey-oss/cookiecutter-uv.git  # once
git fetch upstream && git merge upstream/main
```

Then re-run the tests. Conflicts are most likely in `cookiecutter.json` (keep my defaults, take upstream's structural changes) and the template `README.md`.

---

## Quickstart

On your local machine, navigate to the directory in which you want to
create a project directory, and run the following command:

```bash
uvx cookiecutter https://github.com/osprey-oss/cookiecutter-uv.git
```

or if you don't have `uv` installed yet:

```bash
pip install cookiecutter
cookiecutter https://github.com/osprey-oss/cookiecutter-uv.git
```

Follow the prompts to configure your project. Once completed, a new directory containing your project will be created. Then navigate into your newly created project directory and follow the instructions in the `README.md` to complete the setup of your project.

## Acknowledgements

This project is partially based on [Audrey
Feldroy\'s](https://github.com/audreyfeldroy)\'s great
[cookiecutter-pypackage](https://github.com/audreyfeldroy/cookiecutter-pypackage)
repository.
