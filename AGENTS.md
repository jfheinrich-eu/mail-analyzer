# Mail Analyzer repository instructions

Use [README.md](README.md) for user-facing behavior and [pyproject.toml](pyproject.toml) for Python requirements, dependency pins, and tool configuration. The [project roadmap](docs/project-roadmap.md) links to the GitHub tracking issues.

## Product boundaries

- Mail Analyzer is a Python 3.12+ command-line application for read-only Outlook mailbox analysis. The package lives under `src/mail_analyzer/`, and the CLI entry point is `mail-analyzer`.
- Use Microsoft Graph for read-only mailbox access and SQLite for local persistence. Keep analysis on local SQLite data.
- Preserve the existing Graph permission boundary. Do not send, move, modify, or delete mail, or add write scopes.
- Treat messages, attachments, filenames, and remote API responses as untrusted. Keep credentials, tokens, token caches, and mailbox data out of source control and diagnostic output.

## Engineering and licensing

- Read relevant code, tests, and project decisions before editing. Make the smallest coherent change and preserve existing behavior unless the task changes it.
- Write original code and documentation. Do not copy or closely paraphrase implementation code from external repositories, examples, or generated suggestions that reproduce third-party source. Use external documentation to understand APIs and write an independent implementation.
- Mail Analyzer's code is licensed under `AGPL-3.0-only`. Preserve existing copyright and SPDX notices. Ask before importing or vendoring third-party source.
- Use synthetic data and mocked Graph responses in automated tests. Add focused regression tests for changed behavior.
- Keep source code, identifiers, comments, and repository documentation in English. Use established Markdown conventions and reserve Obsidian front matter for knowledge-base documents.

## Verification and Git

- Run relevant tests and quality checks from `pyproject.toml`, plus `git diff --check`. Report exactly which checks ran and distinguish automated results from live Graph verification.
- Keep commits atomic and use imperative English Conventional Commits. Follow the repository's manual `/commit` workflow, including approval for each exact file group and message. Preserve existing staging.
- Obtain explicit approval before pushing, rewriting history, or discarding work.
