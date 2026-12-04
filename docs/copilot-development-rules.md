# Development Rules

## Language
- English code
- English docstrings
- Type hints everywhere

## Quality Gates
- Ruff clean
- Black clean
- MyPy clean
- PyTest green

## Architecture Rules
Analysis must never read Graph responses directly.
All analysis uses SQLite.

## Security
Allowed Graph permissions:
- User.Read
- Mail.Read
- offline_access

Forbidden:
- Mail.ReadWrite
- Mail.Send
- Mail.Move

Never log access or refresh tokens.

## GitHub
- Protected main branch
- Pull requests only
- CODEOWNER review required
- SHA pinned GitHub Actions

## Database
Never overwrite an existing database silently.
Destructive operations require explicit confirmation.
