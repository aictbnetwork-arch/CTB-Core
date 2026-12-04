<p align="center"><img src="assets/ctb-logo.jpg" width="120" alt="CTB Network logo"></p>

# CTB Network — Foundation
**Founded under the name Nexus.Zero · Security first · Verify the code**

CTB is a pre-mainnet independent Layer 1 blockchain project. This repository contains its initial public design documents, a supply arithmetic reference and an experimental local proof-of-work block validator. It is not a production blockchain or wallet.

| Specification | Design target |
|---|---|
| Consensus | Proof of Work |
| Mining candidate | RandomX |
| Maximum supply | 85,000,000 CTB |
| Pioneer allocation | 30,000,000 CTB |
| PoW allocation | 55,000,000 CTB |
| Target block interval | 150 seconds (proposed) |
| Mainnet target | 17 June 2027, subject to readiness and security review |

## Project status
- Completed in this release: initial public documentation and reference supply arithmetic.
- Existing Pioneer program: off-chain reward accounting, not blockchain mining.
- Development roadmap: CTB Core, TITAN, wallet, testnet, independent audit, migration and mainnet. Core development has begun with a local-only prototype; the full network, RandomX, transfers and mainnet are not delivered.

## Documents
[Technical design](WHITEPAPER.md) · [Roadmap](ROADMAP.md) · [Supply policy](TOKENOMICS.md) · [Security](SECURITY.md) · [Manifesto](MANIFESTO.md) · [Founder](FOUNDER.md) · [Türkçe](docs/README.tr.md)

Project website: https://golddtrader.com/ctbnetwork/mining/

No guaranteed price, returns or absolute security. Technical claims require reproducible evidence.

## Developer resources
- [Consensus draft](specs/CTB-0001-consensus.md)
- [Native mining design](specs/CTB-0002-mining.md)
- [Pioneer migration](specs/CTB-0003-pioneer-migration.md)
- [Supply reference and tests](reference/README.md)
- [Testnet and node plan](docs/TESTNET.md)
- [Mainnet readiness](docs/MAINNET-CHECKLIST.md)
- [Threat model](docs/THREAT-MODEL.md)
- [Public identity and integrations](docs/INTEGRATIONS.md)
- [Pioneer platform and media](docs/PIONEER.md)

Run reference tests: `python -m unittest discover -s reference -v`.

## Core development — 0.0.1
[Local proof-of-work prototype](devnet/README.md): real hash search and local subsidy-only block validation using a temporary SHA-256d development backend. No real-value coins or network deployment.

```sh
python -m devnet --blocks 3
python -m unittest discover -s devnet/tests -v
```

## CTB TITAN Miner — developer preview
[Source code and usage](miner/README.md): opt-in local CPU miner, real measured hash rate, bounded sessions, three duty-cycle modes and a desktop dashboard. No real CTB rewards, native RandomX or public network yet.
