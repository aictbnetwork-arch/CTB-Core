# Native wallet integration requirements
CTB is a native independent Layer 1 coin, not a deployed contract token.

Required before submitting wallet integrations: finalized network identifiers and genesis; address encoding and checksum; derivation policy; transaction format; signature test vectors; fee, confirmation and reorganization behavior; verified public node and explorer; official branding and licensing; recovery and invalid-network tests.

Native network: `ctb-mainnet-v1`. Genesis: `009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1`. A token contract address and EVM chain ID do not apply. Public health endpoints are documented in the integration dossier; they are not a confirmed wallet RPC service. Never substitute another asset's identifiers. No external wallet support is claimed.

[Trust Wallet dossier](../integrations/trust-wallet/README.md) · [Node preview](../node-preview/README.md)
