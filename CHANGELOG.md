# Changelog

## CTBV7 validating-node preview — 2026-12-07
- Publish native V7 source, matching consensus release fingerprint and MIT license for the standalone preview.
- Add independent local chain database, explicitly configured peer synchronization and read-only APIs.
- Offline acceptance: sync from Genesis to archived heights 100 and 131, reject a tampered block, reject incompatible release, verify release fingerprint.
- Publish downloadable archive, SHA-256 checksum and 256 × 256 PNG project logo.
- No mining, inbound transaction submission, automatic peer discovery or live independent internet sync certification in this preview.

## Foundation documentation 0.1 — 2026-12-04
- Initial README, technical design draft, supply policy, security policy, founder statement and roadmap.
- No executable node, miner, wallet or live blockchain included.

## Local core prototype 0.0.1
- Add canonical local block encoding, bounded CPU nonce search, fixed low-difficulty SHA-256d work, parent and subsidy checks, deterministic chain replay and regression tests.
- No mainnet, RandomX integration, P2P, signed transfers, wallet, or Pioneer migration delivered.

## TITAN Miner developer preview 0.0.1
- Add local CPU mining engine, measured hash rate, manual start, cooperative stop, bounded sessions, three duty-cycle modes, Tk desktop dashboard and cross-platform CLI tests.
- Local development SHA-256d only; no transferable CTB or mobile binaries.
