#!/usr/bin/env python
from __future__ import annotations

import os
import shutil
import subprocess
import sys

PROJECT_DIRECTORY = os.path.realpath(os.path.curdir)


def remove_file(filepath: str) -> None:
    os.remove(os.path.join(PROJECT_DIRECTORY, filepath))


def remove_dir(filepath: str) -> None:
    shutil.rmtree(os.path.join(PROJECT_DIRECTORY, filepath))


def move_file(filepath: str, target: str) -> None:
    os.rename(os.path.join(PROJECT_DIRECTORY, filepath), os.path.join(PROJECT_DIRECTORY, target))


def move_dir(src: str, target: str) -> None:
    shutil.move(os.path.join(PROJECT_DIRECTORY, src), os.path.join(PROJECT_DIRECTORY, target))


def run_step(description: str, command: list[str]) -> bool:
    """Run a setup command; never abort project generation on failure."""
    try:
        subprocess.run(command, cwd=PROJECT_DIRECTORY, check=True, capture_output=True, timeout=300)  # noqa: S603
    except (OSError, subprocess.SubprocessError) as e:
        print(f"WARNING: {description} failed, skipping: {e}", file=sys.stderr)
        return False
    return True


def setup_repository() -> None:
    """Init git, sync dependencies, install pre-commit and make the first commit."""
    if os.environ.get("COOKIECUTTER_SKIP_POST") == "1":
        return
    has_git = shutil.which("git") is not None
    if has_git and not os.path.isdir(os.path.join(PROJECT_DIRECTORY, ".git")):
        run_step("git init", ["git", "init", "-b", "main"])
    if shutil.which("uv") is not None:
        run_step("uv sync", ["uv", "sync"])
        if has_git and os.path.isfile(os.path.join(PROJECT_DIRECTORY, ".pre-commit-config.yaml")):
            run_step("pre-commit install", ["uv", "run", "pre-commit", "install"])
    if has_git and os.path.isdir(os.path.join(PROJECT_DIRECTORY, ".git")):
        # Only commit when the repo has no commits yet; --no-verify because hooks may reformat files.
        head = ["git", "rev-parse", "--verify", "HEAD"]
        has_commits = subprocess.run(head, cwd=PROJECT_DIRECTORY, capture_output=True).returncode == 0  # noqa: S603
        if not has_commits and run_step("git add", ["git", "add", "-A"]):
            run_step(
                "first commit",
                ["git", "commit", "--no-verify", "-m", "chore: initial commit from cookiecutter-uv fork"],
            )


if __name__ == "__main__":
    if "{{cookiecutter.include_github_actions}}" != "y":
        remove_dir(".github")
    else:
        if "{{cookiecutter.docs_tool}}" not in ["mkdocs", "zensical"] and "{{cookiecutter.publish_to_pypi}}" == "n":
            remove_file(".github/workflows/on-release-main.yml")

    if "{{cookiecutter.docs_tool}}" == "mkdocs":
        remove_file("zensical.toml")
    elif "{{cookiecutter.docs_tool}}" == "zensical":
        remove_file("mkdocs.yml")
    else:  # none
        remove_dir("docs")
        remove_file("mkdocs.yml")
        remove_file("zensical.toml")

    if "{{cookiecutter.agent_files}}" != "y":
        remove_file("AGENTS.md")
        remove_file("CLAUDE.md")
        remove_dir(".claude")
        remove_dir(".cursor")

    if "{{cookiecutter.dockerfile}}" != "y":
        remove_file("Dockerfile")

    if "{{cookiecutter.codecov}}" != "y":
        remove_file("codecov.yaml")
        if "{{cookiecutter.include_github_actions}}" == "y":
            remove_file(".github/workflows/validate-codecov-config.yml")

    if "{{cookiecutter.devcontainer}}" != "y":
        remove_dir(".devcontainer")

    if "{{cookiecutter.open_source_license}}" == "MIT license":
        move_file("LICENSE_MIT", "LICENSE")
        remove_file("LICENSE_BSD")
        remove_file("LICENSE_ISC")
        remove_file("LICENSE_APACHE")
        remove_file("LICENSE_GPL")

    if "{{cookiecutter.open_source_license}}" == "BSD license":
        move_file("LICENSE_BSD", "LICENSE")
        remove_file("LICENSE_MIT")
        remove_file("LICENSE_ISC")
        remove_file("LICENSE_APACHE")
        remove_file("LICENSE_GPL")

    if "{{cookiecutter.open_source_license}}" == "ISC license":
        move_file("LICENSE_ISC", "LICENSE")
        remove_file("LICENSE_MIT")
        remove_file("LICENSE_BSD")
        remove_file("LICENSE_APACHE")
        remove_file("LICENSE_GPL")

    if "{{cookiecutter.open_source_license}}" == "Apache Software License 2.0":
        move_file("LICENSE_APACHE", "LICENSE")
        remove_file("LICENSE_MIT")
        remove_file("LICENSE_BSD")
        remove_file("LICENSE_ISC")
        remove_file("LICENSE_GPL")

    if "{{cookiecutter.open_source_license}}" == "GNU General Public License v3":
        move_file("LICENSE_GPL", "LICENSE")
        remove_file("LICENSE_MIT")
        remove_file("LICENSE_BSD")
        remove_file("LICENSE_ISC")
        remove_file("LICENSE_APACHE")

    if "{{cookiecutter.open_source_license}}" == "Not open source":
        remove_file("LICENSE_GPL")
        remove_file("LICENSE_MIT")
        remove_file("LICENSE_BSD")
        remove_file("LICENSE_ISC")
        remove_file("LICENSE_APACHE")

    if "{{cookiecutter.layout}}" == "src":
        if os.path.isdir("src"):
            remove_dir("src")
        move_dir("{{cookiecutter.project_slug}}", os.path.join("src", "{{cookiecutter.project_slug}}"))

    setup_repository()
