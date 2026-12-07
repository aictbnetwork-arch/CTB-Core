<p align="center"><img src="assets/ctb-logo.jpg" width="110" alt="CTB Network logo"></p>

# CTB Network — Completed milestones

**Nexus.Zero · CTBV7 · 7 December 2026 · Block 606**

This chronological record contains completed milestones only. Completion refers to the stated scope and project-reported acceptance evidence, not an independent security audit.

| # | Completed milestone | Evidence / scope |
|---:|---|---|
| 1 | Project foundation | CTB name, logo, Nexus.Zero identity and public documentation |
| 2 | Independent Layer 1 design | SHA-256d Proof of Work, native CTB, eight decimal places |
| 3 | Supply configuration | 85M maximum, 55M mining cap, 30M locked Pioneer reserve |
| 4 | Pioneer web platform | Initial platform and mining dashboard deployed; legacy rewards are off-chain |
| 5 | Database backup | MySQL backup and verification of 26 tables reported |
| 6 | Local PoW prototype | Actual hash search and local block validation |
| 7 | Candidate network | Genesis, block storage, candidate mining and signed transfer |
| 8 | Native PoW block processing | Nonce, target/hash validation, cumulative work and block templates |
| 9 | Native issuance | 25 CTB block subsidy and reported supply parameters |
| 10 | Native transaction processing | UTXO-based signed transactions, TXID and transaction admission |
| 11 | Early Mainnet activation — 5 Dec | ctb-mainnet-v1, preserved genesis and production checkpoint |
| 12 | GoldDTrader node | Production blockchain service deployed |
| 13 | MyBirdFarm node | Second hosting node deployed; HTTP routing repaired |
| 14 | Public mining permission | public_mining=true and actual native CTB blocks produced |
| 15 | Windows desktop node | Local node and Solo Mining with actual block production |
| 16 | Native wallet | Personal keys/addresses, encrypted wallet file and local signer |
| 17 | Chain backups | Blockchain export, source and database backups |
| 18 | AutoSync and Fork Guardian deployment | Synchronization and fork-guard jobs reported installed |
| 19 | Confirmed native transfer — 7 Dec | Signed CTB transfer reported confirmed at block 502 |
| 20 | Bridge contract build milestone | Ethereum and TRON-targeted Solidity source compiled; local EVM-mode exercises reported, not live bridge deployment |
| 21 | Validator configuration milestone | Revised 1-of-1 configuration prepared; single trust dependency |
| 22 | V7 installer preparation | Windows and cPanel installers and common release manifest |
| 23 | Windows V7 installation — 7 Dec | Successful installation, backup and restart reported |
| 24 | GoldDTrader V7 installation | Node.js and cPanel lock issues resolved; live installer confirmation |
| 25 | GoldDTrader web wallet deployment | Unified wallet files installed; deployment milestone only |
| 26 | MyBirdFarm V7 installation | Successful installation, backup, restart and live confirmation |
| 27 | V7 module deployment | Asset, order, pool, market maker, reference-price and bridge modules installed; installation is the completed milestone |
| 28 | Shared release configuration | Identical V7 release ID and activation configuration |
| 29 | Chain history preservation | All three nodes retained height 604, matching tip and chainwork |
| 30 | Post-upgrade block template validation | Three nodes returned height 605 and 25 CTB reward |
| 31 | **Post-upgrade real mining** | **Blocks 605–606; +50 CTB issued** |
| 32 | **Post-upgrade synchronization** | **3/3 nodes reported the same height 606, tip and chainwork** |
| 33 | Public technical documentation update | Whitepaper, tokenomics, consensus/mining specifications, security, architecture and Bitcoin comparison updated |
| 34 | Trust Wallet preliminary inquiry | Integration dossier published and preliminary partnership email sent |
| 35 | CoinMarketCap application preparation | Preview-listing dossier published; preparation milestone only |
| 36 | Independent V7 validating-node preview publication | MIT-licensed source, downloadable archive, matching release fingerprint and four passing offline tests; live public peer acceptance not established |

## Network evidence — operator-reported snapshot

| Metric | Value |
|---|---|
| Network | ctb-mainnet-v1 |
| Mainnet | true |
| Height | 606 |
| Issued CTB | 15,150 |
| Block reward | 25 CTB |
| Chainwork | 1974790694 |
| Tip | `0000004918e41eb274d182e64daf1be8ad2c75443553a4c0d941997668af2560` |
| Genesis | `009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1` |
| Release | `d6a90a0423596441db04da9a5ab8b14df81dce13cf5f8e72be631f176340589a` |
| Observed synchronized nodes | 3 / 3 |

[GoldDTrader health](https://golddtrader.com/ctb-mainnet/health) · [MyBirdFarm health](https://mybirdfarm.com/ctb-mainnet/health)

[System architecture](docs/ARCHITECTURE.md) · [Bitcoin comparison](docs/BITCOIN-COMPARISON.md)
