<p align="center"><img src="assets/ctb-logo.jpg" width="120" alt="CTB Network logo"></p>

# CTB Network — Foundation
**Founded under the name Nexus.Zero · Security first · Verify the code**

CTB is a pre-mainnet independent Layer 1 blockchain project. This repository contains its initial public design documents and a tested supply arithmetic reference, not a functioning blockchain or wallet.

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
- Development roadmap: CTB Core, TITAN, wallet, testnet, independent audit, migration and mainnet. None of these is delivered by this repository.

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
