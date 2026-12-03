#!/usr/bin/env python3
"""Check docstring-only edits against a saved original."""

import argparse
import ast
import tokenize
from pathlib import Path

OWNERS = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)


def load(path):
    """Parse source using its declared encoding."""
    with tokenize.open(path) as stream:
        source = stream.read()
    compile(source, str(path), "exec")
    return ast.parse(source, type_comments=True)


def owners(tree):
    """Return documentable nodes in stable preorder."""
    return [node for node in ast.walk(tree) if isinstance(node, OWNERS)]


def verify(before, after):
    """Return violations and the number of inserted docstrings."""
    old, new = owners(before), owners(after)
    if len(old) != len(new):
        return ["Definition count changed"], 0
    errors = []
    count = 0
    for a, b in zip(old, new):
        label = f'{getattr(b, "name", "<module>")}:{getattr(b, "lineno", 1)}'
        original = ast.get_docstring(a, clean=False)
        current = ast.get_docstring(b, clean=False)
        if original is not None:
            if original != current:
                errors.append(f"{label}: existing docstring changed")
            if not original.strip():
                errors.append(
                    f"{label}: existing empty docstring; manual decision required"
                )
        elif current is None or not current.strip():
            errors.append(f"{label}: missing or empty docstring")
        else:
            del b.body[0]
            count += 1
    if ast.dump(before, include_attributes=False) != ast.dump(
        after, include_attributes=False
    ):
        errors.append("AST differs beyond added docstrings")
    return errors, count


def main():
    """Read arguments and report verification status."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("modified", type=Path)
    args = parser.parse_args()
    try:
        errors, count = verify(load(args.original), load(args.modified))
    except (OSError, SyntaxError, UnicodeError, ValueError) as exc:
        print(exc)
        return 2
    for error in errors:
        print(error)
    print(f"Added docstrings: {count}; violations: {len(errors)}")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
