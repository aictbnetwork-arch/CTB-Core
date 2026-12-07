# Security policy

**Updated 7 December 2026.** CTB's early production network is operational according to project reports. This public repository contains historical reference prototypes and documentation; those prototypes are not production wallet software and must not be used to store or transfer real funds.

Completed operational safeguards reported by the project include signed native transactions, encrypted local wallet files, PoW/chainwork validation, chain/database backups, AutoSync and Fork Guardian deployment and matching post-upgrade chain state across three nodes. See [completed milestones](ROADMAP.md). These are not independent audit findings or guarantees of security.

Please report suspected vulnerabilities privately using the repository's private vulnerability reporting feature once enabled. Do not publish secrets or personal data in public issues. No bug bounty or response-time guarantee is currently announced.

Security gates remain: code review, reproducible builds, fuzzing, consensus invariants, key management, independent testnet and external audit. Never commit API keys, passwords, seeds, private keys, production database exports or user data. Rotate any credential previously exposed.
