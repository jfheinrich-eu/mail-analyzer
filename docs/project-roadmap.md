# Mail Analyzer - Project Roadmap

## Vision
Mail Analyzer is a read-only Outlook mailbox analysis tool.

## Core Principles
- Read-only MVP
- Microsoft Graph as source
- SQLite as persistence
- Analysis operates only on SQLite data
- Reproducible builds

## Architecture
Graph API -> SQLite -> Analysis -> Reporting

## Milestones
### M1 Repository Foundation (Completed)
Bootstrap, config, logging, CI, linting.

### M2 Authentication Foundation (Completed)
MSAL device flow, token cache, silent login.

### M3 Database Foundation (In Progress)
SQLite, SQLAlchemy models, safe initialization, migrations.

### M4 Graph Integration (In Progress)
Graph client, retry handling, whoami command.

### M5 Mailbox Discovery
Folder inventory, counts, mailbox metadata.

### M6 Mail Import
Accounts, folders, senders, messages.

### M7 Analysis Engine
Statistics and cleanup analysis.

### M8 Recommendation Engine
Rule recommendations and scoring.

### M9 Reporting
HTML and CSV reports.

### M10 Hardening
Performance, documentation, release preparation.
