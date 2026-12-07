# CTB Network — Trust Wallet integration request
**Prepared 7 December 2026 · Native Layer 1 coin · Preliminary business-development review**

CTB is a separate SHA-256d PoW chain, not an ERC-20/BEP-20 token. No token contract address or EVM chain ID applies.

## Public project dossier
- Name: CTB Network; ticker: CTB (symbol uniqueness not asserted); native decimals: 8.
- Network: ctb-mainnet-v1; genesis: 009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1.
- Early production activation reported 5 December 2026. Operator snapshot 7 December: height 606, 15,150 CTB issued, 25 CTB subsidy, three matching node tips.
- Maximum supply 85,000,000; mining allocation 55,000,000; locked Pioneer allocation 30,000,000. Issuance is not independently verified circulating supply.
- [Website](https://golddtrader.com/ctbnetwork/mining/) · [Completed milestones](../../ROADMAP.md) · [Architecture](../../docs/ARCHITECTURE.md) · [Bitcoin comparison](../../docs/BITCOIN-COMPARISON.md).
- [Node A health](https://golddtrader.com/ctb-mainnet/health) · [Node B health](https://mybirdfarm.com/ctb-mainnet/health). These are HTTP health interfaces, not a confirmed private load-balanced RPC service.
- [Official 256 × 256 PNG logo](../../assets/ctb-logo-256.png) is now published in the CTB repository. Asset submission still requires an approved native coin identity.
- Production source, transaction serialization/signing vectors, address derivation, fee/UTXO API, broadcast and explorer specifications require separate reproducible verification. Do not infer Bitcoin address compatibility from SHA-256d.

## Integration sequence
1. Request preliminary review from partnerships@trustwallet.com. Obtain a positive business-development decision before Wallet Core implementation or upstream submissions.
2. Confirm native coin identifier, address rules, key derivation, transaction serialization/signing, fee selection and API contract; produce public test vectors and Wallet Core integration tests.
3. Provide private load-balanced node APIs, monitoring and support escalation.
4. Submit Wallet Core changes only after the team's direction; submit native chain logo/metadata to Assets only under the approved identifier and layout.
5. Obtain verified market coverage and CoinMarketCap mapping; never substitute a project-set reference price or another token with ticker CTB.

## Eligibility snapshot
Trust Wallet's published criteria include 3–6 months of stable mainnet operation, top-100 CoinMarketCap standing, major-exchange trading, public developer resources and private load-balanced node APIs. The early CTB network does not yet demonstrate these criteria. This dossier requests preliminary guidance, not an assertion of eligibility or acceptance. No approval, fee commitment or live wallet support is claimed.

## Official references
- https://github.com/trustwallet/developer/blob/master/wallet-core/newblockchain.md
- https://github.com/trustwallet/wallet-core
- https://github.com/trustwallet/assets
- https://github.com/trustwallet/developer/blob/master/assets/requirements.md
- https://coinmarketcap.com/request/

No private keys, seed phrases, account credentials or personal data are included.

The standalone [V7 validating-node preview](../../node-preview/README.md) is publicly available with matching release fingerprint and offline test evidence. It is not a substitute for Wallet Core integration or a verified load-balanced production RPC service.
