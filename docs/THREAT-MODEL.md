# Threat model and completed safeguards

Updated 7 December 2026. Reported operational safeguards include SHA-256d PoW and chainwork processing, encrypted local wallet storage, signed native transactions, chain/database backups, AutoSync/Fork Guardian deployment and matching V7 chain state on three project nodes. See [completed evidence](../ROADMAP.md). These facts do not close the risk register or constitute independent adversarial testing.
| Risk | Acceptance evidence |
|---|---|
| Consensus divergence | Cross-platform deterministic test vectors |
| Inflation or overflow | Integer bounds and independent review |
| Hashpower concentration | Mining distribution and attack-cost analysis |
| Reorganizations | Chainwork, undo and confirmation tests |
| Eclipse and Sybil | Peer diversity and adversarial networking |
| Resource exhaustion | Bounded validation and fuzzing |
| Key compromise | Established crypto, offline signing and recovery review |
| Pioneer claim fraud | Reconciliation, authorization and replay tests |
| Supply chain | Reviewed dependencies, signed and reproducible builds |
| Guardian AI failure | Read-only monitoring; no consensus or custody authority |
| Post-quantum transition | Reviewed standardized algorithms and benchmarks |

This is a risk register, not a security audit. Independent review and remediation remain required.
