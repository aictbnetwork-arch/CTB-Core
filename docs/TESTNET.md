# Testnet and node operations — development record

**Updated 7 December 2026.**

## Completed project-reported milestones

- Local PoW development prototype and Mainnet candidate network operated; candidate mining and signed transfer reported.
- Initial production network `ctb-mainnet-v1` activated on 5 December 2026 with preserved genesis history.
- Windows, GoldDTrader and MyBirdFarm nodes deployed; second-node routing fixed.
- Persistent block history, chainwork, backup/export, synchronization and fork-guard operations deployed.
- V7 installed on all three nodes; post-upgrade native blocks 605 and 606 produced and matching chain state observed.

This establishes project-operated node agreement, not an independently operated public testnet or a reproducible public full-node release.

## Original public testnet requirements retained

Publish distinct testnet genesis/network identity, verified seed/port/RPC documentation, reproducible builds and checksums. Run independently operated nodes across different networks. Observe sync, orphan rates, timing, resources, partitions, invalid block handling and recovery. Publish actual read-only explorer metrics, restrict privileged RPC, enforce authentication and protect credentials. Validate miner, wallet and explorer; publish test vectors and findings, reset policy and separation from mainnet. Testnet coins have no promised monetary value.

[Completed milestones](../ROADMAP.md) · [Readiness checklist](MAINNET-CHECKLIST.md)
