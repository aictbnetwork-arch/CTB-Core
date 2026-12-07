# CTB-0001: Consensus specification — implementation record

**Updated 7 December 2026.** This document records implemented milestones, not a frozen wire-format specification.

## Completed production milestones

- Independent UTXO Layer 1, native CTB, SHA-256d Proof of Work, eight decimal places.
- Network identifier: `ctb-mainnet-v1`.
- Genesis: `009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1`.
- Block target/hash processing, cumulative work and chain selection, persistent chain and signed native transactions.
- Supply parameters: 85M maximum, 55M mining cap, 30M locked reserve; 25 CTB template subsidy.
- Three deployed V7 nodes reported identical height 606 and cumulative work 1974790694.
- Native signed transfer reported confirmed at block 502.

See [acceptance evidence](../ROADMAP.md).

## Original validation requirements retained

- Specify canonical transaction and block serialization, byte order, bounds, versioning and signature domains.
- Verify parent, PoW, target bounds, timestamps, transaction commitments and input authorizations.
- Reject duplicate inputs, missing UTXOs, overflow and unauthorized issuance.
- Coinbase rewards must not exceed subsidy plus valid fees; reserve claims separately reconciled.
- Select valid chain with greatest cumulative work; test reorganization and undo data.
- No administrator, AI monitor or founder bypass.
- Distinguish production and test networks; publish address prefixes, ports, peer discovery and test vectors.

The original RandomX/ASERT candidates are not verified production rules. SHA-256d is the deployed PoW algorithm. Complete wire specification, cross-platform tests and independent audit remain distinct from deployment evidence.
