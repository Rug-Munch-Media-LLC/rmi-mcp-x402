# Supported networks and assets (coffer_client)

This client pays only options that a server actually advertises in its 402
challenge. It does **not** maintain its own payable-asset list — an option is
payable when the challenge contains it AND this client can build and sign the
`/v1/x402/verify` body for it (F2/F4).

## What it can pay today

- EVM `exact` offers (CAIP-2 `eip155:*`) on the networks the server advertises
  and for which a receiving wallet + EIP-7702 verifier exist. This includes
  Base, Ethereum and Arbitrum by default on x402-coffer; Pry additionally
  advertises Polygon, Optimism, BNB Chain, Avalanche and Base Sepolia when their
  RPC entries are configured.
- Assets named in the challenge: USDC/USDT are quoted 1:1 with USD; any other
  asset needs `extra.decimals` and `extra.usdPerUnit`. Without them the client
  refuses the offer **before** broadcasting anything.
- Solana and TRON offers only when the chosen server advertises them with a real
  verifier. Pry's TRON entry is scaffolded and is therefore never advertised.

## Not supported

- **Bitcoin / BTC** — no verifier or payTo format. Adding a catalogue row would
  advertise a payment that cannot be verified.
- Any EVM chain without an RPC/verifier on the server side, even if it appears
  in a catalogue table.
- Any offer whose verify body cannot be signed (missing wallet/key/intent
  scheme) — this fails closed with no funds moved.

The authoritative per-server matrix lives with the servers:
`x402-coffer/docs/SUPPORTED-NETWORKS.md` and
`pryscraper/docs/SUPPORTED-NETWORKS.md`.

## Reporting credit

The F2/F4 client hardening was prompted by a private, responsible vulnerability
report from **0xSCSamurai (dappconsulting)**.
