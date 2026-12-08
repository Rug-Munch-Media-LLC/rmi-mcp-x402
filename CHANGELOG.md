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
- A genuine thank-you to **0xSCSamurai (dappconsulting)**. He used our free,
  no-cost local dry-run/tip setup to pin commit `b24c069` and reproduce the
  findings on his own machines with no hosted deployment and no real-user funds.
  His report was precise, severity-honest (he downgraded F2 from Critical to
  High and flagged F3 as intended behaviour), and came with concrete suggested
  directions — exactly how a researcher helps a project get better. Thanks for
  the tip and for building with us.
- Report bugs the same way: use the private channel in [SECURITY.md](SECURITY.md)
  (or a Security Advisory), never a public issue for a live vulnerability.
  Include the pinned commit, affected paths, reproduction steps and a PoC.
  Community members can also contribute fixes through [CONTRIBUTING.md](CONTRIBUTING.md).

### Added
- See git history for prior changes (pre-changelog).

