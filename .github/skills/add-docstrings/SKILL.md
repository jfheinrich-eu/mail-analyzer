---
name: add-docstrings
description: Add missing Python docstrings to exactly one active or explicitly attached Python file, preserving executable code and existing documentation, with mandatory AST verification.
argument-hint: "[optional Python file]"
disable-model-invocation: true
---
# Add Python docstrings — 1.0.0

## Scope and preflight

- Use the explicitly supplied Python file, otherwise the uniquely identifiable active Python editor file. If editor context is absent or ambiguous, ask the user to attach the file. Never guess from open tabs or workspace search. Process the entire file, not just a selection.
- Require one saved `.py` file. Ask the user to save pending editor changes before proceeding if synchronization cannot be confirmed. Read applicable project instructions. Preserve all existing changes.
- Locate [verify.py](scripts/verify.py) relative to this skill. If unavailable, stop. Before editing, create a byte-for-byte temporary snapshot outside the repository, using the active Python environment. Keep it unchanged until verification is complete. Never use Git HEAD as the baseline.
- Parse the original using Python AST. If invalid, stop. Enumerate module, class, sync/async function and method owners, including private and nested definitions. Identify missing docstrings using `ast.get_docstring(node, clean=False) is None`. Existing empty docstrings are policy conflicts: report them and ask rather than overwriting them.

## Edit only documentation

- Add a meaningful PEP 257 docstring to every missing owner. Follow the project docstring convention; otherwise use concise English PEP 257 prose. Describe actual behavior, arguments, returns, yields and relevant exceptions when useful. Never invent behavior or repeat type annotations unnecessarily.
- Insert as the first AST statement in the owner body. For multiline declarations anchor after the terminating colon. For one-line suites, expand only as needed to insert the docstring. Preserve decorators, comments, shebang, encoding, imports, existing docstrings, line endings and all unrelated text. Insert module documentation before imports, including future imports.
- Do not refactor, rename, add annotations, alter configuration, run auto-fixes, or edit other project files. Do not remove existing standalone strings, including possible attribute documentation; report suspicious ones separately.
- Reread the saved file after editing. Run `python <absolute-validator-path> <snapshot-path> <target-path>` with correctly quoted actual paths. The validator must exit zero. It removes only newly inserted docstrings from the final AST before comparing with the original AST, and checks every owner for documentation.
- Inspect a textual diff against the snapshot as well: allow only docstring insertions and strictly necessary suite indentation/line breaks. AST equality does not prove comments or formatting were preserved. Do not run Black in write mode. Repair at most three times, explaining each repair. Never overwrite concurrent user edits or revert the entire target blindly.
- If verification fails or cannot run, report failure; do not claim success. Remove the temporary snapshot after successful validation or when no longer needed, retaining it only if needed for safe recovery and reporting its path. Never stage or commit.

## Report

Report target path, number of inserted docstrings, AST verification exit status, textual diff review result, and any unresolved issues. If no documentation is missing, leave the file untouched and still verify it. Success requires both AST verification and textual diff review. Do not claim semantic equivalence beyond the intended changes to runtime `__doc__` and source locations.
