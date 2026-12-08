# Changelog

All notable changes to this project are documented here.
Format based on Keep a Changelog; versioning: SemVer.

## [Unreleased]
### Security
- F2: `coffer_client` builds and signs the verify body with `amount_usd`
  BEFORE broadcasting; unquotable offers move no funds.
- F4: the verify body carries the payer and a signed intent.
- Documented the server-driven payable-network matrix in
  `docs/SUPPORTED-NETWORKS.md`.

### Credits
- Thanks to **0xSCSamurai (dappconsulting)** for the private, responsible report.

### Added
- See git history for prior changes (pre-changelog).

