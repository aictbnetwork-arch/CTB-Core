<p align="center"><img src="assets/ctb-logo.jpg" width="110" alt="CTB Network logo"></p>

# CTB Network — Roadmap & completed milestones

**Nexus.Zero · CTBV7 · 7 December 2026 · Block 606**

The completed-milestone sections are chronological and retain their original scope. Future work appears separately at the end. Completion refers to stated acceptance evidence, not independent security certification.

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

## V8 completed milestones — 9 December 2026

| # | Completed milestone | Evidence / scope |
|---:|---|---|
| 37 | V8 network activation | Both observed production web nodes reported V8 active at height 1,259 |
| 38 | V8 Oracle publication | Recorded quote starting at height 1,223; two signatures verified; historical publication only |
| 39 | Android release installation | Version 1071 release build and RSA 3072-bit signature verified; installed on a physical device via wireless ADB |
| 40 | Version 1072 source update | Nine files applied; backup confirmed; no ledger or consensus changes reported by installer |
| 41 | Consensus security checks | 12/12 local checks passed |
| 42 | Transaction integrity checks | 8/8 local checks passed |
| 43 | Wallet integrity checks | 2/2 local checks passed |
| 44 | Oracle signature and validity checks | 5/5 local checks passed |
| 45 | Fixed payment validation | 12/12 local checks passed |
| 46 | Integration verification | 5/5 local fixture groups passed: mining reward, payment, signed reserve purchase, local API and mock RPC |
| 47 | Source syntax verification | 126 Python and 14 JavaScript files passed; not a vulnerability scan |
| 48 | Security report authentication | Ed25519 detached manifest signature and all SHA-256 file hashes verified against the original report bundle |

**Operator-reported V8 snapshot:** network `ctb-mainnet-v1`; GoldDTrader and MyBirdFarm each reported height 1,259 and V8 active. Historical V7 evidence above remains unchanged.

[Engineering & Security Verification Report — CTB-SEC-2026-001](docs/security/CTB-SEC-2026-001/SECURITY-VERIFICATION.md) · [Recorded evidence and signature](docs/security/CTB-SEC-2026-001/README.md)

## Roadmap — In Development / Pending Verification

The following items are not completed production milestones. Dates are not promised. Acceptance requires documented evidence.

| Area | Next milestone / acceptance criteria |
|---|---|
| Oracle reliability | Continuous fresh quote publication, recovery after outages, independent signer operation and redundant market sources |
| Live payments | Deploy and verify TRC20/BEP20 USDT scanning, order expiry and late payment reconciliation, real credit, duplicate protection and confirmed CTB reserve purchase end to end |
| Payment safeguards | Validate production key custody, RPC failover, reconciliation and reserve controls; confirm recovery before enabling real funds |
| Wallet releases | Verify latest Android payment countdown and status updates on device; validate signed OTA, localization, referral links and iOS/PWA support |
| Emission and mining | Verify actual 600-second target, deterministic subsidy schedule toward 2250, supply accounting, candidate 20+5 reward activation and fee allocation |
| Mining pools | Public pool discovery, validated share accounting and mature reward distributions across independent operators |
| Decentralization | Independent internet node synchronization, direct peer discovery, NAT/relay resilience and operation without either founding web node |
| Digital assets and DEX | Production verification of signed swaps, Token Factory, liquidity operations, reserve conservation and synthetic asset disclosures |
| Interoperability | Validate bridges and external-wallet support; pursue Trust Wallet and market-data listing processes without claiming approval |
| Security assurance | Reproducible builds, dependency review, fuzzing, load tests, key management, isolated adversarial testnet, backup restore and independent external audit |
| Documentation | Publish reproducible release evidence and operator instructions; protect secrets and private user data |

