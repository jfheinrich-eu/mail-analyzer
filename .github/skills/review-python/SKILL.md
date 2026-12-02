---
name: review-python
description: Improve explicitly supplied Python files or directories for Python style, documentation, typing, and clean code, then run the repository's required quality checks.
argument-hint: "<file-or-directory> [<file-or-directory> ...]"
disable-model-invocation: true
---
Improve Python source code in the files or directories supplied as arguments, then validate the repository.

## Arguments and scope

- Require at least one path argument. If none is provided, ask the user which files or directories to process; do not assume the whole repository.
- Resolve each path from the repository root unless it is absolute. Confirm each exists and is a file or directory before changing anything.
- Treat supplied paths as the complete edit scope. For a directory, include its Python source and test files recursively; ignore generated files, virtual environments, caches, and non-Python files.
- Do not modify files outside the supplied paths. If a required repository-wide check fails because of an out-of-scope file, report the exact failure and ask before expanding the edit scope.
- Preserve existing user changes and unrelated behavior. Do not stage, commit, or discard files.

## Improve the Python code

1. Read applicable repository instructions and inspect all in-scope Python files and relevant tests before editing.
2. Follow the repository's configured conventions and official Python style and documentation guidance, including PEP 8 and PEP 257. Use clear names, focused functions, consistent formatting, and concise, accurate docstrings where appropriate.
3. Improve type safety using precise annotations, appropriate standard or project types, and explicit handling of optional values and errors. Avoid `Any`, unchecked casts, broad exception handling, and silent fallbacks unless existing project conventions and a concrete need justify them.
4. Apply clean-code improvements only when they clarify correctness or maintainability. Keep changes surgical, preserve public behavior, and do not perform unrelated refactoring.
5. Add or adjust focused tests for behavior changed by the work. Use synthetic or mocked data; never access a real mailbox or expose credentials, token caches, or mailbox content.
6. Format only in-scope Python paths with the project's configured Black formatter. Resolve lint and type issues in scope without suppressing meaningful diagnostics or weakening configuration.

## Validation

Run these commands from the repository root, in order, and report each result accurately:

1. `ruff check .`
2. `black . --check`
3. `python -m pytest`
4. `mypy src`

Do not claim a command passed unless it completed successfully. If a tool is unavailable, report that explicitly; do not install dependencies or alter project configuration without authorization. If a check fails, inspect the diagnostics, fix in-scope causes, and rerun the failed check and any checks affected by the fix. For failures outside the supplied paths, leave those files untouched and ask before broadening scope.

## Report

Summarize the files changed and the meaningful improvements. List all four checks with pass/fail/not-run status and include any remaining failures or scope limitations.
