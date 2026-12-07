# CTB-0002: Native mining — implementation record

**Updated 7 December 2026.**

## Completed milestones

The production network uses SHA-256d. Windows Solo Mining and native block production have been demonstrated in project reports. The three V7 nodes returned next block 605 and a 25 CTB subsidy; the network subsequently advanced to height 606 with 50 additional CTB and matching chain tips.

A miner requests a candidate block from a node, searches nonces for a hash meeting the network target, and submits a candidate for validation. Accepted subsidy-bearing blocks create native mining issuance; fees transfer existing coins.

[Completed milestone evidence](../ROADMAP.md) · [System architecture](../docs/ARCHITECTURE.md)

## Original interface and acceptance requirements

- Block template: previous block, commitments, target, timestamp bounds, version, height and permitted coinbase value.
- Candidate submission with explicit validation errors.
- Solo mining: informed opt-in, CPU controls, pause/stop, measured hash rate, acceptance and resource warnings.
- Pool protocol: independent templates, distinct share/network targets, stale/duplicate-share rejection, transparent payouts and fees.
- Monitoring from observed data, never fabricated hash rates or blocks.
- Known-answer tests, target boundaries, invalid header rejection, independent agreement, reorg/difficulty stress tests and subsidy accounting.

The original RandomX candidate is research rather than the deployed algorithm. BIP22/23 are design references, not compatibility claims. Full pool and mobile acceptance are separate from native Solo Mining.

https://github.com/bitcoin/bips/blob/master/bip-0022.mediawiki
https://github.com/bitcoin/bips/blob/master/bip-0023.mediawiki
https://github.com/tevador/RandomX

Never mine on a visitor's device without informed permission.
