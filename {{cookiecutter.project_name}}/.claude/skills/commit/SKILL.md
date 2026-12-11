---
name: commit
description: Commit the current changes with a conventional-commit message. Use when asked to commit.
---

1. Run `git status` and `git diff` to see what changed.
2. Stage specific files by name. Never use `git add -A` or `git add .`.
3. Write a conventional-commit message (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`). Subject under 72 characters. The body explains why, not what.
4. Commit, then run `git status` to confirm the tree is clean.
5. Do not push unless asked.
