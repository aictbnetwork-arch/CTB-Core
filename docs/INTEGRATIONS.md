# Public discovery and integration roadmap

Status: pre-mainnet. No external listing or wallet support is claimed.

## Google
Verify ownership in https://search.google.com/search-console/; publish an indexable project landing page with canonical URL, Organization structured data, official social links and a sitemap. Submit the sitemap. Indexing is not guaranteed.
Documentation: https://developers.google.com/search/docs/appearance/structured-data/organization

## Market data
Publish auditable supply figures, a live explorer and genuine trading-market information when available. Apply through official channels only.
- CoinMarketCap: https://support.coinmarketcap.com/hc/en-us/articles/360043659351-Listings-Criteria
- CoinGecko: https://support.coingecko.com/articles/9489827481-how-to-list-a-new-cryptocurrency-on-CoinGecko

## Native wallet integration
Freeze reviewed network identifiers, address format, transaction encoding, signing rules, derivation policy and RPC interfaces. Provide reproducible test vectors, live nodes, explorer and logo. Submit integrations only after technical readiness.
- Trust Wallet: https://github.com/trustwallet/developer/blob/master/wallet-core/newblockchain.md
- Other wallet providers: evaluate their respective integration and acceptance policies.

CTB is intended as a native coin, not a BEP20 or ERC20 token. Never fabricate contract addresses, exchange volumes, supply figures or listing status. A metadata file is not a listing or wallet integration.
