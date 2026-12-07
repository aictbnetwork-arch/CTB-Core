# CTB Network — Development Roadmap and Progress

**Founder:** Nexus.Zero  
**Status snapshot:** 7 December 2026 · CTBV7 · `ctb-mainnet-v1`

CTB is an independent SHA-256d Proof-of-Work Layer 1 project. The early production network is running; the public launch/readiness milestone of **17 June 2027** remains conditional on security and readiness. This is distinct from the initial network activation on 5 December 2026.

## Status definitions

- **Completed:** a milestone supported by reported project acceptance evidence.
- **In Development:** implementation or deployment exists, but activation, integration, device testing or full acceptance is outstanding.
- **Roadmap:** planned work; completion is not claimed.

The live-network evidence below is based on project operator installation and PowerShell health outputs, not an independent audit. Deployed V7 code is distinct from the older reference code currently in this repository.

## 1. Foundation and Pioneer platform

| Milestone | Status | Scope / evidence |
|---|---|---|
| Project foundation | Completed | CTB identity, logo, Nexus.Zero, public design documentation |
| Layer 1 architecture | Completed | Independent chain, SHA-256d PoW, native CTB |
| Supply policy | Completed | 85,000,000 CTB maximum; 55,000,000 PoW allocation; 30,000,000 locked Pioneer allocation; eight decimal places |
| Pioneer web platform | Completed | Initial website and mining dashboard deployed |
| Pioneer account and UI features | In Development | Registration, login, profiles, referrals, badges, chat, admin tools, multilingual and responsive interface, statistics |
| Legacy deposit and market UI | In Development | USDT/TRC20 RPC monitoring, deposit/withdrawal screens, order entry, market UI; end-to-end settlement not established |
| Database backup | Completed | Project reports MySQL backup and verification of 26 tables |
| Pioneer migration | In Development | Preserve account balances and reconcile distribution; on-chain Pioneer distribution was zero at snapshot |

## 2. Blockchain core and early Mainnet

| Milestone | Status | Scope / evidence |
|---|---|---|
| Local PoW prototype and candidate network | Completed | Local hash search, candidate chain, initial signed transfer |
| Genesis and chain storage | Completed | Persistent chain, genesis, block history and queries |
| PoW consensus and chainwork | Completed | SHA-256d block templates, nonce/hash validation, cumulative work and chain selection |
| Mining issuance | Completed | 25 CTB subsidy verified; maximum supply and locked reserve reported by health API |
| Native transactions | Completed | UTXO-based transactions, ECDSA signing, TXID generation, transaction admission and confirmed transfers |
| Transaction safety and edge cases | In Development | Double-spend, mempool, maturity, fee accounting and supply boundary review; independent adversarial verification outstanding |
| Early Mainnet activation (5 Dec) | Completed | `ctb-mainnet-v1`, preserved genesis, checkpoint, production chain reported at height 12 |
| Public mining permission | Completed | `public_mining: true`; actual PoW blocks produced |
| Long-term emission schedule | In Development | Preserve 85M cap and allocations; final long-term issuance/halving schedule and 2250 target require validation |

## 3. Wallets, miners and network operations

| Milestone | Status | Scope / evidence |
|---|---|---|
| Windows node and solo miner | Completed | Local node, wallet CLI and actual mining |
| Native wallet and signing | Completed | Personal address/key generation, encrypted wallet file, local signer and signed CTB transfers |
| Wallet interface integration | In Development | QR, send/receive, browser signing, balances, history and unified wallet integration |
| Mobile clients | In Development | Android mining source, foreground-service design, iOS PWA; signed release and physical-device acceptance outstanding |
| Mining pool | In Development | Pool implementation, shares and payout integration; live end-to-end acceptance outstanding |
| Explorer | In Development | Core block/transaction queries available; public UI and multi-asset explorer integration require verification |
| Three-node operation | Completed | Windows, GoldDTrader and MyBirdFarm report matching chain state |
| Node deployment fixes | Completed | Second-node HTTP routing repaired; both cPanel services deployed and restarted |
| AutoSync / Fork Guardian | Completed | Existing synchronization and fork-guard jobs deployed; V7 nodes report identical chain tips |
| Recovery and backup | Completed | Chain export and database/source backups reported |
| Fully independent P2P | In Development | Peer configuration and discovery, NAT traversal, independent bootstrap and failover; global decentralized operation not established |
| Real native CTB transfer | Completed | Project reports a signed CTB transfer confirmed at block 502; acceptance is distinct from web balance UI verification |

## 4. V7 unified finance architecture

| Milestone | Status | Scope / evidence |
|---|---|---|
| Unified wallet deployment | Completed | GoldDTrader web wallet installation reported successful; production UX acceptance remains separate |
| Unified wallet features | In Development | Portfolio, asset details/logos, price references, QR, history, multi-asset balances, mining-account linkage |
| Multi-asset consensus implementation | In Development | Asset issue/burn, reserve accounting, signatures, atomic swap, double-spend checks, compatibility and explorer APIs installed; not activated |
| Consensus activation configuration | Completed | Same activation height 900 and release ID on all three nodes |
| Native order book | In Development | Buy/sell orders, locked balances, cancellation, partial fills, automatic matching, fees and settlement code deployed |
| Protocol liquidity pools | In Development | Protocol-owned/keyless pool architecture, balance checks, restricted spends, AMM and fee collection; live finance validation outstanding |
| Automatic market maker | In Development | Micro-order engine, matching and reference-price logic; actual funded operation not demonstrated |
| CTBUSDT / CTBETH | In Development | External bridge configuration and backing required before real external deposits/issuance |
| CTBGold, CTBBTC, CTBTRX, CTBSOL | Roadmap | Appropriate backing, external integration and asset-specific verification required; no live issuance claimed |

## 5. External bridges

| Milestone | Status | Scope / evidence |
|---|---|---|
| Ethereum and TRON bridge source | In Development | Lock/redeem, issuance proofs, signature validation, replay protection, decimal conversion and wallet integration |
| Local contract build | Completed | Solidity contract compilation reported; local Ethereum/EVM-mode test exercises reported |
| Validator configuration | Completed | Revised 1-of-1 validator configuration prepared; this is a single trust dependency, not decentralized bridge validation |
| External bridge deployment | In Development | No Ethereum/TRON production deployment or funded bridge demonstrated; `external_bridge_active: false` |
| TRON native runtime compatibility | In Development | EVM-mode local tests do not establish real TVM/Mainnet behavior |
| Independent bridge security review | Roadmap | Required before reliance on custody/backing |

## 6. V7 deployment and post-upgrade acceptance — 7 December 2026

| Milestone | Status | Evidence |
|---|---|---|
| Windows V7 installation | Completed | Installer reported success, backup and target restart |
| GoldDTrader V7 installation | Completed | Node.js path and cPanel locking issues resolved; installer reported live confirmation |
| MyBirdFarm V7 installation | Completed | Installer reported live confirmation |
| Shared activation manifest | Completed | Identical release, checkpoint and activation height on all nodes |
| Production backup and history preservation | Completed | All nodes initially retained height 604 and matching chain tip; installer backups reported |
| Mining template compatibility | Completed | All three nodes returned next height 605 and 25 CTB reward |
| **Post-V7 real block production** | **Completed** | Height advanced 604 → 606; issued supply 15,100 → 15,150 CTB |
| **Post-V7 three-node synchronization** | **Completed** | All three nodes reported identical height, tip and chainwork at height 606 |
| Multi-asset activation | In Development | Scheduled at block 900; `asset_active: false` at snapshot |
| Live order book, AMM, market maker and settlement | In Development | Activation and live transaction verification outstanding |

## Verified project-reported network snapshot

| Metric | Value |
|---|---|
| Network | `ctb-mainnet-v1` |
| Mainnet flag | true |
| Height | 606 |
| Native CTB issued | 15,150 CTB |
| Block subsidy | 25 CTB |
| Maximum supply | 85,000,000 CTB |
| Locked Pioneer reserve | 30,000,000 CTB |
| PoW cap | 55,000,000 CTB |
| Matching nodes | 3 / 3 observed |
| Chainwork | 1974790694 |
| Tip | `0000004918e41eb274d182e64daf1be8ad2c75443553a4c0d941997668af2560` |
| Genesis | `009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1` |
| V7 release | `d6a90a0423596441db04da9a5ab8b14df81dce13cf5f8e72be631f176340589a` |
| Multi-asset activation height | 900 (294 blocks remaining at snapshot) |
| Multi-asset active | false |
| External bridge active | false |

Public health endpoints: [GoldDTrader](https://golddtrader.com/ctb-mainnet/health) · [MyBirdFarm](https://mybirdfarm.com/ctb-mainnet/health). The third node is the operator's local Windows node. A matching tip confirms observed agreement, not independent ownership or a guarantee of decentralization.

## 7. Remaining readiness work

- Verify block 900 activation and post-activation cross-node agreement.
- Verify live signed multi-asset transactions, order matching, AMM, market maker, fee accounting and adversarial cases.
- Deploy and verify external bridges, reserves and redemption before making backing claims.
- Complete Pioneer reconciliation and migration, mobile signed builds and physical-device tests.
- Verify independent node bootstrap, pool payouts, NAT traversal, failover and recovery.
- Publish reproducible production source/builds and test evidence; conduct independent security review and remediate findings.
- TITAN, RandomX, Quantum Shield and Guardian AI remain research/development targets, not active production consensus claims.
- Keep the 17 June 2027 public readiness target conditional.

No guaranteed price, return, liquidity or absolute security. CTB's current native PoW chain is operational, but the wider financial ecosystem is not yet fully live.

---

# Türkçe — Geliştirme özeti

**7 Aralık 2026 · CTBV7 · 606. blok**

| Aşama | Durum |
|---|---|
| Proje kimliği, Layer 1 mimarisi ve 85 milyon arz politikası | Tamamlandı |
| Pioneer web platformu ve veritabanı yedeği | Tamamlandı |
| Genesis, SHA-256d PoW, chainwork, yerel işlemler ve blok üretimi | Tamamlandı |
| 5 Aralık 2026 erken Mainnet aktivasyonu | Tamamlandı |
| Windows düğümü, Solo Mining, şifreli cüzdan ve imzalı CTB transferi | Tamamlandı |
| GoldDTrader ve MyBirdFarm düğümleri, AutoSync/Fork Guardian, zincir yedekleri | Tamamlandı |
| 502. blokta gerçek CTB transferi | Tamamlandı |
| Üç düğümde V7 kurulumu ve ortak 900. blok manifesti | Tamamlandı |
| GoldDTrader birleşik web cüzdanı kurulumu | Tamamlandı |
| 605 ve 606. blokların V7 sonrası üretimi, 50 CTB yeni üretim | Tamamlandı |
| Üç düğümde aynı 606. blok, tip ve chainwork | Tamamlandı |
| Çoklu varlık konsensüsü, emir defteri, AMM, Market Maker | Şu anda geliştiriliyor — kod kuruldu, aktivasyon bekliyor |
| Android/iOS, Mining Pool, Explorer ve bağımsız P2P | Şu anda geliştiriliyor — uçtan uca doğrulama gerekli |
| Ethereum/TRON köprüleri | Şu anda geliştiriliyor — yerel derleme tamamlandı, canlı dağıtım yok |
| CTBGold ve diğer harici varlıklar, Pioneer zincir geçişi | Yol haritası / geliştirme |
| Bağımsız güvenlik denetimi, TITAN ve kuantum güvenliği | Yol haritası |
| 17 Haziran 2027 geniş kapsamlı halka açık hazırlık hedefi | Koşullu hedef |

Son operatör çıktılarında 15.150 CTB üretildi, 30 milyon Pioneer rezervi kilitli, üç düğüm eşleşiyor. Çoklu varlık konsensüsü henüz aktif değil; dış ağ köprüleri kapalı. Bu veriler bağımsız denetim değildir. Depodaki eski prototip dosyaları ile canlı V7 dağıtımı birbirinden ayrıdır.

**Nexus.Zero · Independent Blockchain. Real Mining. Decentralized Finance.**
