# Python review standards

- PEP 8: https://peps.python.org/pep-0008/
- PEP 257: https://peps.python.org/pep-0257/
- Typing specification: https://typing.python.org/en/latest/spec/

Prefer explicit contracts, cohesive functions, meaningful names and accurate documentation of non-obvious arguments, results, exceptions and side effects. Do not invent behavior or enforce arbitrary function lengths. Preserve supported Python versions. Type checking is not proof of runtime correctness.

## Optional repository configuration (requires approval)

Merge into existing configuration; do not replace existing settings blindly.

```toml
[tool.ruff.lint]
extend-select = ["D", "B018"]

[tool.ruff.lint.pydocstyle]
convention = "pep257"

[tool.mypy]
strict = true
```

Review rule conflicts and existing project conventions before adoption. The validator uses a deliberately conservative policy: all standalone literal string expressions outside actual docstrings are rejected, including legitimate attribute/additional docstrings. Public documentation uses a naming heuristic, not __all__ or decorator semantics; overloads and special methods may require project-specific policy decisions. Generated files with nonstandard locations must be excluded during scope enumeration. No automatic exceptions or configuration changes are authorized.
