<p align="center"><img src="assets/ctb-logo.jpg" width="140" alt="CTB Network logo"></p>

# CTB Network
**Independent Blockchain · Real Mining · Nexus.Zero**

CTB is an independent SHA-256d Proof-of-Work Layer 1 blockchain. The early production network was activated on 5 December 2026. CTBV7 was deployed to three observed nodes on 7 December, with real native block production continuing after the upgrade. On 9 December, both observed web nodes reported V8 active at height 1,259.

## Completed network milestones

**Project-reported snapshot — 7 December 2026**

| Metric | Reported value |
|---|---|
| Network | ctb-mainnet-v1 |
| Consensus | SHA-256d Proof of Work |
| Maximum supply | 85,000,000 CTB |
| PoW cap | 55,000,000 CTB |
| Locked Pioneer reserve | 30,000,000 CTB |
| Block height | 606 |
| Native issued amount | 15,150 CTB |
| Block subsidy | 25 CTB |
| Synchronized nodes | 3 / 3 observed |
| Post-V7 mining | Blocks 605–606, 50 CTB newly issued |
| Native signed transfer | Reported confirmed at block 502 |

## V8 engineering and security verification — 9 December 2026

| Recorded check | Result |
|---|---|
| Consensus, transaction, wallet and Oracle checks | 27/27 local tests passed |
| Fixed payment checks | 12/12 local tests passed |
| Integration groups | 5/5 local fixture groups passed |
| Source syntax checks | 140/140 passed (126 Python, 14 JavaScript) |
| Report authentication | Ed25519 manifest signature and full original bundle SHA-256 checks verified |

[Read the English security report](docs/security/CTB-SEC-2026-001/SECURITY-VERIFICATION.md) · [Evidence and report authentication](docs/security/CTB-SEC-2026-001/README.md) · [Completed milestones and future roadmap](ROADMAP.md)

These are recorded AI-assisted internal checks, not an independent third-party certification, a production payment activation or a security guarantee.

## Run your own CTB validating node

[Download V7 node preview](releases/CTB-Full-Node-V7-Preview.zip) · [Source code and installation](node-preview/README.md) · [SHA-256 checksum](releases/CTB-Full-Node-V7-Preview.sha256)

The MIT-licensed read-only preview uses the matching V7 consensus rules and an independent chain database. Offline tests passed; public internet synchronization by an independent operator is not yet verified. The preview has no mining, transaction submission or automatic peer discovery.

## Explore CTB

| Document | Contents |
|---|---|
| [Roadmap](ROADMAP.md) | Completed milestones, acceptance evidence and separate pending development tasks |
| [System architecture](docs/ARCHITECTURE.md) | Diagrams of native mining, wallet, nodes, ledger, supply and installed V7 modules |
| [CTB vs Bitcoin](docs/BITCOIN-COMPARISON.md) | Detailed technical comparison, logos and architecture diagrams |
| [Trust Wallet integration dossier](integrations/trust-wallet/README.md) | Native-chain preliminary inquiry and documentation |
| [CoinMarketCap listing dossier](integrations/coinmarketcap/README.md) | Prepared preview-listing information |
| [Public integration record](docs/INTEGRATIONS.md) | Application preparation and outreach |

```mermaid
flowchart LR
    W["🔐 CTB wallet"] --> N["⛓️ CTB node"]
    M["⛏️ SHA-256d miner"] --> N
    N <--> G["🌐 GoldDTrader"]
    N <--> B["🌐 MyBirdFarm"]
    N --> L["📚 Native CTB ledger"]
    classDef ctb fill:#123d31,stroke:#d4af37,color:#fff
    class W,N,M,G,B,L ctb
```

## Why CTB is different

CTB has its own genesis, native issuance and fixed maximum supply policy, rather than operating as a token on an existing chain. It combines native PoW mining, local key custody, a desktop node and web-wallet deployment. The installed V7 module architecture adds a distinct software direction; installation is not evidence of live financial execution.

[Project website](https://golddtrader.com/ctbnetwork/mining/) · [GoldDTrader node health](https://golddtrader.com/ctb-mainnet/health) · [MyBirdFarm node health](https://mybirdfarm.com/ctb-mainnet/health)

## Foundation documents and historical developer resources

[Technical design](WHITEPAPER.md) · [Supply policy](TOKENOMICS.md) · [Security](SECURITY.md) · [Manifesto](MANIFESTO.md) · [Founder](FOUNDER.md)

- [Consensus draft](specs/CTB-0001-consensus.md)
- [Native mining design](specs/CTB-0002-mining.md)
- [Pioneer migration design](specs/CTB-0003-pioneer-migration.md)
- [Supply reference and tests](reference/README.md)
- [Testnet and node plan](docs/TESTNET.md)
- [Mainnet readiness checklist](docs/MAINNET-CHECKLIST.md)
- [Threat model](docs/THREAT-MODEL.md)
- [Public identity and integrations](docs/INTEGRATIONS.md)
- [Pioneer platform and media](docs/PIONEER.md)
- [Historical local PoW prototype](devnet/README.md)
- [Historical TITAN Miner developer preview](miner/README.md)

These foundation documents and historical prototypes may describe earlier design stages. They are not the deployed V7 production source. The separate node-preview directory now contains a matching V7 validating-node source distribution. This is a read-only preview, not a production security audit. No price, returns, liquidity or absolute security guarantees.
