<p align="center">
  <img src="assets/social-media-preview-compress.png" alt="Mail Analyzer social media preview" width="700">
</p>

# Mail Analyzer

[![CI](https://github.com/jfheinrich-eu/mail-analyzer/actions/workflows/ci.yaml/badge.svg?branch=main&event=push)](https://github.com/jfheinrich-eu/mail-analyzer/actions/workflows/ci.yaml?query=branch%3Amain)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Fjfheinrich-eu%2Fmail-analyzer%2Fcoverage-badge%2Fcoverage.json)](https://github.com/jfheinrich-eu/mail-analyzer/actions/workflows/ci.yaml?query=branch%3Amain)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/)
[![Read-only](https://img.shields.io/badge/mailbox-read--only-success)](#security)

Read-only Outlook Mailbox Analysis.

## Status

Early development.

The CLI supports health reporting, interactive sign-in, local database initialization, and current-user lookup. Mailbox analysis and report generation are not implemented yet.

## Security

The application supports Microsoft Graph sign-in and a read-only `GET /me` profile lookup. The `whoami` command prints the current user's display name, mail address, and user principal name to the terminal. The Graph client currently exposes GET requests only; it does not send, modify, move, or delete mail.

The `db-init` command creates the local database schema. It does not fetch or store mailbox data.

The documented delegated Microsoft Graph scopes are:

- `User.Read`
- `Mail.Read`
- `offline_access`

No mail-write scope is requested.

No software can guarantee that access will never be compromised. Before mailbox analysis is implemented, it must use defense-in-depth controls:

- Protect any persistent token cache with operating-system access controls; never log or commit tokens, credentials, or mailbox content.
- Use HTTPS with certificate validation, fixed trusted Graph endpoints, request timeouts, and response-size limits.
- Treat messages, attachments, filenames, and API responses as untrusted; validate inputs and never execute attachments.
- Use parameterized database queries and safely escape rendered report content.

These controls reduce risk but cannot eliminate compromise. Requirements for future mailbox analysis are not claims that unimplemented access paths are already protected. The CI workflow runs Bandit source scans and `pip-audit` vulnerability checks against the resolved runtime, development, and build-tool dependency set.

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

You can run these `poe` tasks:

```bash
$ poe
Configured tasks:
  lint
  format-check
  type-check
  test
  bandit
  validate              Run all standard project validation checks
  fix                   Automatically fix linting and formatting issues
  audit                 Run dependency audit
```

## Commands

```bash
mail-analyzer health
mail-analyzer login
mail-analyzer db-init
mail-analyzer whoami
```

The first sign-in displays a device code. Later sign-ins can use the local token cache.

`whoami` retrieves the current user's profile with Graph `GET /me`.

## License

Mail Analyzer's code is licensed under [AGPL-3.0-only](LICENSE).

## Provenance

- Jörg Heinrich wrote the [Bot Approval workflow](.github/workflows/bot-approval.yml) and reuses it across his projects.
- The images and logos in [`assets/`](assets/) were created with ChatGPT.
- Parts of the code were created with the support of AI (GitHub Copilot, ChatGPT Codex)
