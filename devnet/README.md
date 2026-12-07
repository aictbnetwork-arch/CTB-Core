# Historical CTB Core local PoW prototype 0.0.1

> Historical source snapshot. The separate deployed CTBV7 production network uses SHA-256d and reached block 606 on 7 December 2026 according to project operator outputs. See [current milestones](../ROADMAP.md). This prototype has not been converted into the production node.

**Development only. Not a public testnet, native wallet or production blockchain.**

This prototype performs actual CPU hash search and independently revalidates a local, in-memory chain of subsidy-only blocks. It uses SHA-256d at fixed low difficulty solely to exercise the validation path during the initial RandomX research phase. The domain and genesis sentinel are deliberately local-only; this is not the CTB mainnet genesis. It has no balances usable outside the example, and does not migrate or distribute Pioneer funds.

Run from the repository root, using Python 3.10+:

```sh
python -m devnet --blocks 3
python -m unittest discover -s devnet/tests -v
python -m unittest discover -s reference -v
```

The local header is domain bytes, unsigned big-endian 32-bit height, 32-byte previous digest, 32-byte nonzero recipient identifier, unsigned big-endian 64-bit reward and nonce. The recipient is not an address or public key. Work target is fixed at 2^244-1; digest is double SHA-256 interpreted as a big-endian integer. Reward follows reference/supply.py. No normal transactions are supported: signature and UTXO spending validation are deferred rather than accepting unsigned transfers. The chain is a linear replay model; it does not yet handle forks, network peers, difficulty adjustment, timestamp validation, persistent storage or mining pools.

Historical development goals: review upstream and licensing, formalize transaction format and signature verification, evaluate RandomX, implement chainwork and reorganization, node storage and P2P. Do not use this prototype with real funds.
