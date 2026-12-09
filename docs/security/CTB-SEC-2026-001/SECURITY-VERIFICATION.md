# CTB NETWORK — Engineering & Security Verification Report

**CTB-SEC-2026-001 | December 9, 2026 | V8 Mainnet**

**Founder identity:** Nexus.Zero

**Review method:** AI-assisted internal security testing and review of recorded operational evidence.

**39/39 local security and payment tests passed · 5/5 local integration groups passed · 140/140 source syntax checks passed.**

This report lists only completed checks and recorded milestones. Results apply to the tested source snapshots and fixtures; operational milestones are based on user-supplied logs. Local tests do not establish live deployment or complete security. No independent third-party certification is claimed.

## 01 — Network & deployment milestones

- **Mainnet activation:** Network identity ctb-mainnet-v1; V8 active on both reported web nodes.

- **Node synchronization:** GoldDTrader and MyBirdFarm each reported height 1,259 on December 9, 2026. Earlier three-node synchronization and relay health checks were reported successful.

- **Mining & transfer:** SHA-256d proof-of-work block production and signed transaction acceptance demonstrated in project records.

- **Android release:** Release APK built, RSA 3072-bit signing verified, and version 1071 installed on a physical Android device using wireless ADB.

- **Source update:** Version 1072 installer reported backup and successful application of nine source files, with no ledger or consensus changes.

- **Oracle publication:** Historical quote publication at start height 1,223, with two verified signatures, was recorded in the supplied operational log.

## 02 — Consensus, wallet & Oracle security

- **Consensus and chain boundaries | 12/12:** Genesis identity; valid proof of work; wrong genesis; wrong parent; wrong network; invalid difficulty; reserve tampering; future timestamp; invalid proof of work; excessive reward; checkpoint mismatch; mainnet parent mismatch.

- **Transaction integrity | 8/8:** Valid transfer; double spend; overspend; signature tampering; wrong owner; duplicate input; immature mining reward; signing-domain replay.

- **Wallet integrity | 2/2:** Message tampering rejected; encrypted wallet round-trip, wrong password and altered ciphertext checks passed.

- **Oracle validation | 5/5:** Valid two-signer quote; single signer rejection; duplicate signer rejection; stale quote rejection; tampered quote rejection.

## 03 — Payment & integration security

- **Fixed payment tests | 12/12:** Allowed amounts; atomic cursor advancement; BSC precision; duplicate detection; exact credit; native transfer review routing; missing order; old block; one pending order; wrong amount; wrong owner; wrong sender.

- **Reward fixture:** Historical and candidate 20+5 CTB rewards and proof-of-work validation passed locally.

- **Payment fixture:** Automatic fixed-USDT credit using mock finalized receipts; sender binding; duplicate and replay rejection; cursor recovery.

- **Reserve purchase fixture:** Signed CTB purchase; existing test reserve; fee and supply conservation; restart and rebroadcast idempotency; confirmation.

- **Local API fixture:** Signed wallet API; no public credit route; replay and wrong-signer rejection.

- **RPC fixture:** RPC configuration and probe plumbing passed with mock responses.

- **Source syntax | 140/140:** 126 Python AST checks and 14 JavaScript syntax checks passed. Syntax checks are not vulnerability scans.

## Evidence and report authentication

Recorded test logs, the audit test script and the source SHA-256 manifest are included in `evidence/`. The report bundle is authenticated using a detached Ed25519 signature over `SHA256SUMS.txt`. The included public key is a newly generated report-specific key, not a founder or third-party certification key.

Prepared with ChatGPT (AI-assisted review). Founder approval/signature: reserved for Nexus.Zero.

For verification instructions see `VERIFY.md`.
