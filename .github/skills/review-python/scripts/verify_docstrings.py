#!/usr/bin/env python3
"""Validate Python docstring placement and public documentation."""

import argparse
import ast
import sys
import tokenize
from pathlib import Path
from typing import List, Set

EXCLUDED = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "build",
    "dist",
    ".tox",
    ".nox",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    "node_modules",
}


def collect(paths: List[str]) -> List[Path]:
    """Resolve explicit paths and discover Python files without following symlinks."""
    files: Set[Path] = set()
    for value in paths:
        path = Path(value)
        if path.is_symlink() or not path.exists():
            raise ValueError(f"Invalid or symlink path: {path}")
        if path.is_file():
            if path.suffix != ".py":
                raise ValueError(f"Not a Python file: {path}")
            files.add(path.resolve())
        elif path.is_dir():
            for item in path.rglob("*.py"):
                relative = item.relative_to(path)
                if EXCLUDED.intersection(relative.parts):
                    continue
                if (
                    item.is_file()
                    and not item.is_symlink()
                    and not any(p.is_symlink() for p in item.parents)
                ):
                    files.add(item.resolve())
        else:
            raise ValueError(f"Unsupported path: {path}")
    if not files:
        raise ValueError("No Python files found")
    return sorted(files)


def inspect_source(
    source: str, filename: str, require_public: bool = False
) -> List[str]:
    """Detect misplaced strings and optionally require public docstrings."""
    tree = ast.parse(source, filename=filename)
    errors: List[str] = []
    owners = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
    allowed: Set[ast.AST] = set()
    for node in ast.walk(tree):
        if (
            isinstance(node, owners)
            and ast.get_docstring(node, clean=False) is not None
        ):
            allowed.add(node.body[0])
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Expr)
            and isinstance(node.value, ast.Constant)
            and isinstance(node.value.value, str)
            and node not in allowed
        ):
            errors.append(
                f"{filename}:{node.lineno}: DOC001 "
                "standalone string outside docstring position"
            )
    if require_public:

        def visit(node: ast.AST, public: bool = True) -> None:
            """Check public definitions, including constructors of public classes."""
            if isinstance(node, owners):
                name = getattr(node, "name", "<module>")
                public = public and (not name.startswith("_") or name == "__init__")
                if public and not (ast.get_docstring(node) or "").strip():
                    errors.append(
                        f"{filename}:{getattr(node, 'lineno', 1)}: "
                        f"DOC002 missing or empty docstring: {name}"
                    )
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    public = False
            for child in ast.iter_child_nodes(node):
                visit(child, public)

        visit(tree)
    return sorted(errors)


def main() -> int:
    """Run validation and return a nonzero exit status on any failure."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--require-public", action="store_true")
    args = parser.parse_args()
    try:
        files = collect(args.paths)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    failures = 0
    for path in files:
        try:
            with tokenize.open(path) as stream:
                errors = inspect_source(stream.read(), str(path), args.require_public)
        except (OSError, SyntaxError, UnicodeError, ValueError) as exc:
            errors = [f"{path}: {exc}"]
        for error in errors:
            print(error, file=sys.stderr)
        failures += len(errors)
    print(f"Docstring validation: {len(files)} files, {failures} errors")
    return int(failures > 0)


if __name__ == "__main__":
    sys.exit(main())
