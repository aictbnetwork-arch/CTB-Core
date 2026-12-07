# CTB Network — Technical whitepaper and implementation status

**Revision 7 December 2026 · CTBV7 · Nexus.Zero**

## Operational foundation — Completed

CTB is an independent UTXO-based Layer 1 blockchain with native CTB and SHA-256d proof of work. Early production activation was reported on 5 December 2026. On 7 December, Windows, GoldDTrader and MyBirdFarm nodes reported matching height 606, tip and cumulative work after V7 deployment. A signed native transfer was reported confirmed at block 502.

| Parameter | Project-reported production snapshot |
|---|---|
| Network | ctb-mainnet-v1 |
| Genesis | `009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1` |
| PoW | SHA-256d |
| Native signatures | ECDSA |
| Maximum supply | 85,000,000 CTB |
| Mining cap | 55,000,000 CTB |
| Locked Pioneer allocation | 30,000,000 CTB |
| Native issued at height 606 | 15,150 CTB |
| Block subsidy | 25 CTB |
| Decimal places | 8 |
| Target block interval | 150 seconds (published design target) |

## Implementation milestones

**Completed (reported scope):** genesis and persistent chain history; native block template and PoW validation; chainwork; signed native CTB transactions; local encrypted wallet and signer; Windows solo miner; three-node deployment and matching chain state; V7 installation and post-upgrade real block production.

The V7 deployment includes asset, order, pool, market maker, reference-price and bridge software modules. Installation does not establish live financial execution or asset backing.

## Supply and migration

The Pioneer program is distinct from native PoW issuance. The 30M reserve remains locked in the reported snapshot; native Pioneer distribution was zero at the prior reported health snapshot. A final emission schedule and migration claims must be established by reviewed rules. See [supply policy](TOKENOMICS.md).

## Historical design and security research

The original draft evaluated RandomX, ASERT-like difficulty, hybrid Schnorr/ML-DSA signatures and Guardian AI. These are historical research directions, not the production consensus or verified security properties. Operational SHA-256d must not be described as RandomX.

The project retains the goals of independent verification, reproducible builds, no administrative consensus bypass, adversarial testing and external audit. Early production operation is not certification that all launch gates were satisfied. The June 2027 public readiness milestone remains conditional.

## Evidence and references

[Completed milestones](ROADMAP.md) · [Architecture](docs/ARCHITECTURE.md) · [Bitcoin comparison](docs/BITCOIN-COMPARISON.md) · [Readiness checklist](docs/MAINNET-CHECKLIST.md)

[Bitcoin whitepaper](https://bitcoin.org/bitcoin.pdf) · [Bitcoin Core](https://github.com/bitcoin/bitcoin) · [RandomX research reference](https://github.com/tevador/RandomX) · [ML-DSA research reference](https://csrc.nist.gov/pubs/fips/204/final)

This revision documents operator-reported evidence, not an independent audit or publication of deployed V7 source. The original design remains in Git history.
