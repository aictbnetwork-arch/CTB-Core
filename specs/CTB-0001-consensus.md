# CTB-0001: Consensus design draft
Status: Proposed; not deployment-ready.

Independent UTXO Layer 1; Proof of Work; RandomX candidate; 150-second target interval; ASERT-like difficulty candidate; eight decimal places. Monetary rules and rounding: TOKENOMICS.md and reference/.

## Validation
- Specify canonical transaction and block serialization, byte order, bounds, versioning and signature domains.
- Verify parent, PoW, target bounds, timestamps, transaction commitments and input authorizations.
- Reject duplicate inputs, missing UTXOs, overflow and unauthorized issuance.
- Coinbase rewards must not exceed subsidy plus valid fees; genesis reserve is separately reconciled.
- Select valid chain with greatest cumulative work, not merely greatest height. Test reorganization and undo data.
- No administrator, AI monitor or founder bypass.
- Separate testnet and mainnet genesis, network magic, address prefixes, ports and peer discovery.

## Unresolved
Genesis parameters, difficulty anchor, transaction format, signature scheme, coinbase maturity, resource limits, network identifiers, activation and reserve claims. Freeze only after review and cross-platform tests. No genesis hash or network endpoint has been assigned.
