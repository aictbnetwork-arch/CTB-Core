# Security policy

**Updated 9 December 2026.** CTB's early production network is operational according to project reports. This public repository contains historical reference prototypes and documentation; those prototypes are not production wallet software and must not be used to store or transfer real funds.

Completed operational safeguards reported by the project include signed native transactions, encrypted local wallet files, PoW/chainwork validation, chain/database backups, AutoSync and Fork Guardian deployment and matching post-upgrade chain state across three nodes. See [completed milestones](ROADMAP.md). These are not independent audit findings or guarantees of security.

Please report suspected vulnerabilities privately using the repository's private vulnerability reporting feature once enabled. Do not publish secrets or personal data in public issues. No bug bounty or response-time guarantee is currently announced.

Security gates remain: code review, reproducible builds, fuzzing, consensus invariants, key management, independent testnet and external audit. Never commit API keys, passwords, seeds, private keys, production database exports or user data. Rotate any credential previously exposed.

## Recorded V8 internal security verification

[CTB-SEC-2026-001](docs/security/CTB-SEC-2026-001/SECURITY-VERIFICATION.md) documents 39/39 passing local security and payment tests, 5/5 local integration groups and 140/140 source syntax checks. The [report evidence index](docs/security/CTB-SEC-2026-001/README.md) includes recorded logs, the original signed manifest and report-specific Ed25519 verification key.

This is an AI-assisted internal review of specific source snapshots and fixtures. Syntax checks are not vulnerability scans. A report signature authenticates the manifest with its report-specific key, not the founder's identity or an external auditor. Independent audit and remaining production security gates are tracked separately in [ROADMAP.md](ROADMAP.md).
