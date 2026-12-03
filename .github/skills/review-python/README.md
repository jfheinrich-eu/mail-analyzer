# review-python 2.0.0

Copy the complete `review-python` directory to `.github/skills/review-python/` in your repository (replace the old skill after backing it up). Invoke `/review-python src tests` in Copilot Chat if slash-command discovery is available in your installed version. Use explicit paths. The validator needs Python 3.8+ and no third-party packages.

From the skill directory, run its regression tests:

```sh
python -m unittest discover -s tests -v
```

From the repository root, example manual gate:

```sh
python .github/skills/review-python/scripts/verify_docstrings.py --require-public src
```

Exit codes: 0 pass, 1 source diagnostics, 2 invalid input. The validator does not modify source files. It cannot prove semantic documentation accuracy or enforce Copilot execution; use an independent CI gate for hard enforcement. Existing repository checks remain unchanged. See references for optional configuration and policy limitations.
