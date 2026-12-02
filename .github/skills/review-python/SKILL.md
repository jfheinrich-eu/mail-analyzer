---
name: review-python
description: Review and improve explicitly supplied Python files or directories for PEP 8, PEP 257, typing and maintainability, with mandatory AST docstring validation and repository quality gates.
argument-hint: "<file-or-directory> [<file-or-directory> ...]"
disable-model-invocation: true
---
# Review Python — 2.0.0

## Scope and preflight

- Require explicit paths; ask if absent. Resolve relative paths from the repository root. Reject nonexistent paths and non-Python files. Enumerate the exact Python files before editing, excluding generated files, caches, virtual environments and symlinks. Use explicit file paths for subsequent formatting and validation.
- Read applicable repository instructions, configuration, target files and relevant tests. Inspect existing working-tree changes; preserve them. Do not stage, commit, revert or modify outside scope. Do not change dependencies or quality configuration without permission.
- Locate `scripts/verify_docstrings.py` relative to this SKILL.md, not the repository root. If unavailable, stop and report the blocker. Run the validator on the exact file list before editing to establish baseline diagnostics. A failing baseline is not permission to change out-of-scope files.

## Review and edit

- Apply PEP 8 and PEP 257, precise typing and focused clean-code improvements. Read [standards](references/python-standards.md). Preserve public behavior and compatibility. Avoid unjustified Any, casts, broad exception handling and diagnostic suppression.
- Add accurate docstrings to public modules, classes, functions and methods, and private definitions where useful. Update existing docstrings in place. A docstring must be the first AST statement in its owner body, before assignments, pass, imports or executable statements. For multiline declarations insert after the terminating colon, not after the first physical line. Preserve decorators, encoding declarations and shebangs.
- Before each docstring edit, read the complete definition and anchor the edit to its first body statement. After editing, reread the actual saved file. Verify each intended owner using ast.get_docstring; compare the returned text with the intended text. Never rely on visual inspection or a successful edit tool response alone.
- Add focused tests for changed behavior within scope. Use synthetic or mocked data; never access real mailboxes or expose credentials, token caches or mailbox content.
- Format only the explicit in-scope files with Black. Do not run repository-wide auto-fixes.

## Mandatory acceptance gates

Run from the repository root using the project's Python environment. Substitute the actual validator path and exact file list; do not execute placeholders literally. Quote paths individually using the active shell's syntax.

1. `python <validator-path> --require-public <file1> <file2> ...`
2. `ruff check .`
3. `black . --check`
4. `python -m pytest`
5. `mypy src`

The AST validator is mandatory even when no docstrings were intentionally edited. DOC001 rejects standalone strings outside recognized docstring positions; DOC002 enforces the public documentation policy. Do not delete meaningful attribute or additional documentation merely to satisfy DOC001: report such intentional PEP 258 constructs as policy conflicts and request authorization for a different policy. Do not weaken the validator or skip files to obtain a pass.

Record actual command and exit status. Missing tools, interrupted commands and unavailable results are not passes. Fix only in-scope causes. Allow at most three repair rounds after the initial validation; explain each round. After any edits rerun all five gates against the final state. If a failure is outside scope, or cannot be resolved within the limit, report it and ask before expanding scope. Never claim success unless every gate passes and intended docstrings were verified. Review the final diff for unrelated changes and scope violations.

## Report

Include scope, files changed, substantive improvements, docstring verification results, five gate results (PASS / FAIL / NOT RUN), exit codes, remaining diagnostics, baseline issues, repair rounds and limitations. Distinguish tool-verified facts from qualitative judgments. Overall status: PASS only when all acceptance criteria are met; otherwise INCOMPLETE or FAIL.
