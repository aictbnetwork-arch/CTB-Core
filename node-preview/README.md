# CTB Network — V7 validating-node preview

A controlled, read-only validating-node distribution for the native CTB chain. It contains the V7 consensus sources, not the old local prototype. Release fingerprint: `d6a90a0423596441db04da9a5ab8b14df81dce13cf5f8e72be631f176340589a`. Network: `ctb-mainnet-v1`.

## Windows / Linux / macOS

Install Python 3.11+ and create a virtual environment:

```sh
python -m venv .venv
```

Activate `.venv` on Linux/macOS (`source .venv/bin/activate`) or Windows PowerShell (`.\.venv\Scripts\Activate.ps1`). If activation is restricted, use the virtual environment's Python executable directly.

```sh
python -m pip install -r requirements.txt
python ctb_node.py sync
python ctb_node.py status
python ctb_node.py serve
```

By default, the node connects to the two published HTTPS seed endpoints and listens only on 127.0.0.1:18745. Open http://127.0.0.1:18745/ctb-mainnet/health. `serve` repeats synchronization every 300 seconds. Stop with Ctrl+C. Its independent chain database is stored under `~/.ctb-v7-preview`. Never point this preview at an existing wallet or production node database. Run only one process per data directory.

To configure known independent HTTPS peers, repeat `--peer https://example.org/ctb-mainnet` with their actual addresses. Peers must advertise the identical release fingerprint. The node verifies every downloaded block locally (PoW, difficulty, signatures, inputs, coinbase and cumulative work) and stages competing branches before switching. It checks the historical anchor at height 604 when reached. It rejects unknown releases. The 100,000-block limit is a preview resource ceiling, not a consensus rule. No automatic public peer discovery is included.

Read-only endpoints: `/ctb-mainnet/health`, `/ctb-mainnet/blocks?start=0&limit=16`, `/ctb-mainnet/balance/<64-hex-owner>`, and `/ctb-mainnet/peers`. No mining, transaction broadcast, wallet keys, user accounts, admin API, bridge credentials or production database are included. Do not directly expose the development HTTP server to the internet; any public serving requires a separately secured TLS reverse proxy and resource/rate controls. No inbound write or peer gossip endpoint is provided.

## Evidence

The package's consensus fingerprint was matched against the operator's installed V7 release. Offline tests replayed an archived public chain fixture through height 131, synchronized to height 100 and then 131 from a loopback HTTP seed, rejected a tampered block and rejected a mismatched release. The live 606-block sync and cross-internet independent-node acceptance were not verified in the build environment. This is not a security-audited production release or a full public mining node. It is a first step toward independent validating nodes.

Public documentation: https://github.com/aictbnetwork-arch/CTB-Core
Report ordinary issues at https://github.com/aictbnetwork-arch/CTB-Core/issues. Never disclose seed phrases, private keys, or credentials.

## License

MIT applies to the project-authored code in this standalone preview. Third-party dependencies retain their own licenses. No license grant is made for unrelated project branding or data.
