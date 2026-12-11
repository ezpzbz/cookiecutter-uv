from __future__ import annotations

import json
import re

import pytest

AGENT_FILES = [
    "AGENTS.md",
    "CLAUDE.md",
    ".claude/settings.json",
    ".claude/skills/commit/SKILL.md",
    ".cursor/rules/project.mdc",
]

VARIANTS = [
    pytest.param({}, "src/example_project/", "ty", id="defaults"),
    pytest.param(
        {"layout": "flat", "type_checker": "mypy", "docs_tool": "mkdocs"},
        "example_project/",
        "mypy",
        id="flat-mypy-mkdocs",
    ),
]


def test_agent_files_generated_by_default(bake):
    project = bake()
    for rel_path in AGENT_FILES:
        assert project.has_file(rel_path), f"Expected {rel_path}"


def test_agent_files_disabled(bake):
    project = bake(agent_files="n")
    for rel_path in AGENT_FILES:
        assert not project.has_file(rel_path), f"Did not expect {rel_path}"
    assert not project.has_dir(".claude")
    assert not project.has_dir(".cursor")


@pytest.mark.parametrize(("options", "package_path", "type_checker"), VARIANTS)
def test_agents_md_content(bake, options, package_path, type_checker):
    project = bake(**options)
    content = project.read_file("AGENTS.md")
    assert "{{" not in content
    assert "{%" not in content
    assert f"`{package_path}`" in content
    assert f"Type check with {type_checker}." in content
    assert ("make docs-test" in content) == (options.get("docs_tool") == "mkdocs")


@pytest.mark.parametrize(("options", "package_path", "type_checker"), VARIANTS)
def test_agents_md_make_targets_exist(bake, options, package_path, type_checker):
    project = bake(**options)
    makefile = project.read_file("Makefile")
    targets = set(re.findall(r"`make ([a-z-]+)`", project.read_file("AGENTS.md")))
    assert {"install", "check", "test"} <= targets
    for target in targets:
        assert re.search(rf"^{target}:", makefile, re.M), f"Makefile has no target {target}"


def test_claude_settings_valid_json(bake):
    project = bake()
    settings = json.loads(project.read_file(".claude/settings.json"))
    assert "Bash(git push*)" not in settings["permissions"]["allow"]
    assert "Read(./.env)" in settings["permissions"]["deny"]


def test_claude_md_imports_agents_md(bake):
    assert bake().read_file("CLAUDE.md").startswith("@AGENTS.md")


def test_gitignore_ignores_claude_local_files(bake):
    content = bake().read_file(".gitignore")
    assert "CLAUDE.local.md" in content
    assert ".claude/settings.local.json" in content


@pytest.mark.slow
def test_flat_mypy_mkdocs_project_passes_check_and_tests(bake):
    project = bake(layout="flat", type_checker="mypy", docs_tool="mkdocs")
    project.install()
    project.run_tests()
    project.run_check()


@pytest.mark.slow
def test_post_gen_hook_inits_repo_and_commits(bake, monkeypatch):
    monkeypatch.delenv("COOKIECUTTER_SKIP_POST")
    # CI runners have no git identity, which makes the hook's first commit fail.
    for var in ("GIT_AUTHOR", "GIT_COMMITTER"):
        monkeypatch.setenv(f"{var}_NAME", "Test")
        monkeypatch.setenv(f"{var}_EMAIL", "test@example.com")
    project = bake()
    assert project.has_dir(".git")
    assert (project.path / "uv.lock").is_file()
    assert project.has_file(".git/hooks/pre-commit")
    log = project.run("git log --format=%s", check=True).stdout.splitlines()
    assert log == ["chore: initial commit from cookiecutter-uv fork"]
    assert project.run("git status --porcelain").stdout == ""
