# CTB-0002: Native mining design
Status: Proposed. No mainnet miner is released.

## Real proof of work
A miner obtains a candidate block from an independently validating node, hashes its canonical header with the agreed PoW algorithm and submits a candidate meeting the network target. All full nodes must validate the result and block transactions independently. Only accepted on-chain subsidy-bearing blocks create mining issuance. Fees are transfers, not additional issuance.

RandomX is a candidate, not a finalized algorithm. Evaluate the upstream library at a reviewed immutable revision, document seed selection and activation, verify full/light modes, test CPU architectures and benchmark memory, verification time and hashpower concentration. Never change RandomX parameters silently.

## Interfaces to implement
- Node block template interface: previous block, transaction commitments, target, timestamp bounds, PoW seed, version, height and permitted coinbase value.
- Candidate block submission with explicit validation errors.
- Solo miner: explicit opt-in, configurable CPU threads, pause/stop, hash rate, rejected/accepted blocks and thermal/resource warnings.
- Pool protocol: independently validate templates, distinguish share targets from network target, reject stale or duplicate shares, document transparent payouts and fees.
- Monitoring: observed node data only, no fabricated hash rate or accepted blocks.

BIP 22/23 are design references, not claims of compatibility:
https://github.com/bitcoin/bips/blob/master/bip-0022.mediawiki
https://github.com/bitcoin/bips/blob/master/bip-0023.mediawiki
https://github.com/tevador/RandomX

## Acceptance evidence
Known-answer hash tests; boundary tests for target comparisons; invalid seed/header rejection; independent nodes agree on valid/invalid blocks; reorganization and difficulty stress tests; measurable CPU performance; verified subsidy accounting. Public testnet before real-value mining. Never run mining on visitors' devices without their informed permission.
