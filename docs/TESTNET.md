# Public testnet and node operations plan
Status: planned; no downloadable full node is available here.

Select and review a maintained upstream implementation and license. Build deterministic validation, peer synchronization, durable UTXO storage, chainwork and reorganization handling. Document dependencies and reproducible Linux, Windows and macOS builds as supported.

Generate distinct testnet genesis and network identifiers only after reviewed specifications. Testnet coins have no promised monetary value. Publish checksums, build instructions, seed-node addresses, ports and RPC documentation only after they exist and are verified.

Run independently operated nodes across multiple networks; observe sync, orphan rates, block times, memory and disk usage, partitions, invalid block handling and recovery. Expose read-only explorer metrics from actual node data. Bind privileged RPC locally by default, enforce authentication, never expose wallet credentials or admin interfaces.

Release testnet miner, wallet and explorer only when validated. Publish issue reports, test vectors and security findings. Require a documented reset policy and explicit separation from mainnet.
