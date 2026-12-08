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

See the [GitHub milestones](https://github.com/jfheinrich-eu/mail-analyzer/milestones) for issue assignments and the linked tracking issues for delivery status.

### M1 - Foundation
Repository setup, configuration, logging, CI, and quality checks. [Tracking issue #20](https://github.com/jfheinrich-eu/mail-analyzer/issues/20)

### M2 - Authentication & Graph
MSAL device flow, token cache, silent login, and the read-only Graph client foundation. [Tracking issue #21](https://github.com/jfheinrich-eu/mail-analyzer/issues/21)

### M3 - Persistence & Discovery
SQLite models, session management, safe database initialization, and mailbox discovery. Validate account lookup, folder inventory, and message counts before starting the import. [Tracking issue #22](https://github.com/jfheinrich-eu/mail-analyzer/issues/22)

### M4 - Import Engine
Import account, folder, sender, and message metadata into SQLite with pagination and incremental processing. [Tracking issue #23](https://github.com/jfheinrich-eu/mail-analyzer/issues/23)

### M5 - Analysis & Recommendations
Analyze mailbox activity and score actionable recommendations. [Tracking issue #24](https://github.com/jfheinrich-eu/mail-analyzer/issues/24)

### M6 - Reporting & Release
Generate HTML and CSV reports, finish user documentation, validate the MVP, and prepare the release. [Tracking issue #25](https://github.com/jfheinrich-eu/mail-analyzer/issues/25)
