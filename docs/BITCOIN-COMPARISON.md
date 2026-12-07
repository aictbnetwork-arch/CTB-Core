<p align="center"><img src="../assets/ctb-logo.jpg" width="100" alt="CTB Network logo"> &nbsp; <img src="https://upload.wikimedia.org/wikipedia/commons/4/46/Bitcoin.svg" width="100" alt="Bitcoin logo"></p>

# CTB Network vs Bitcoin — Technical comparison / Teknik karşılaştırma

**CTB snapshot: 7 December 2026 · CTBV7 · block 606**

Bitcoin is the established reference for decentralized proof-of-work money. CTB uses a separate Layer 1 ledger with the same broad PoW algorithm family, its own supply policy and a different application architecture. CTB is not BTC, wrapped BTC, or a Bitcoin sidechain.

## 1. Protocol comparison

| Property / Özellik | Bitcoin (BTC) | CTB Network (CTB) |
|---|---|---|
| Network origin | 2009 | Early production activation reported 5 Dec 2026 |
| Independent blockchain | Yes | Yes, project-reported native chain |
| Consensus | Proof of Work | Proof of Work |
| Mining hash | SHA-256d | SHA-256d |
| Native transaction model | UTXO | UTXO-based |
| Native unit | BTC | CTB |
| Nominal maximum supply | 21 million BTC | 85 million CTB |
| Mining allocation | Native subsidy issuance | 55 million CTB cap |
| Dedicated Pioneer reserve | None | 30 million CTB locked |
| Decimal places | 8 | 8 |
| Initial block subsidy | 50 BTC | 25 CTB |
| Subsidy at CTB snapshot | 3.125 BTC (2024 halving era) | 25 CTB |
| Target block interval | 600 seconds | 150 seconds (CTB published design target) |
| Chain selection | Cumulative proof of work | Cumulative proof of work |
| Transaction signatures | ECDSA and Schnorr | Native ECDSA |
| Personal key custody | Supported | Encrypted wallet and local signer |
| Mining | Established ASIC and pool ecosystem | Reported Windows Solo Mining and native block production |
| Node synchronization | Mature global P2P ecosystem | Three observed synchronized project nodes |
| Network security maturity | Long public operating history and broad scrutiny | Early-stage operation; evidence limited to reported project acceptance |
| Base-layer built-in exchange | No native order-book/AMM consensus | V7 order and pool module deployment documented; this is not evidence of live exchange functionality |
| Native external-asset bridge | Not a Bitcoin base-layer function | V7 bridge module deployment documented; no live bridge functionality claimed |

## 2. What makes CTB different? / CTB'nin farkı nedir?

**Independent chain, not a token.** CTB has a separate Genesis, native block issuance and its own ledger. Its project-reported native mining and signed transfers are not transactions on Bitcoin, Ethereum or BNB Chain.

**Different supply structure.** Bitcoin's issuance is based on mining subsidy. CTB defines an 85M cap split between 55M PoW capacity and 30M locked Pioneer allocation. This is a structural difference, not a claim that a larger supply creates greater value.

**Shorter target block interval.** CTB's published 150-second target is one quarter of Bitcoin's 600-second target. A target is not measured throughput, actual confirmation latency or equivalent security.

**Integrated access.** The completed CTB milestones include desktop node/mining software, an encrypted native wallet and a web-wallet file deployment. The architecture brings these components into a single project, rather than claiming that Bitcoin cannot provide comparable interfaces through external applications.

**Different software direction.** CTBV7 includes deployed asset, order book, pool and reference-price modules. The architectural difference is that CTB's project builds those components into its own protocol software. Module installation alone does not prove live financial settlement, liquidity or external backing.

## 3. Architecture comparison

```mermaid
flowchart LR
    subgraph BTC["₿ BITCOIN"]
      BW["Wallets"] --> BN["Bitcoin nodes"]
      BM["SHA-256d miners"] --> BN
      BN --> BL["BTC UTXO ledger"]
    end
    subgraph CTB["CTB NETWORK"]
      CW["CTB wallet / signer"] --> CN["CTB nodes"]
      CM["SHA-256d Solo Mining"] --> CN
      CN --> CL["CTB native UTXO ledger"]
      CN --- CI["V7 installed finance modules"]
    end
    classDef btc fill:#7c4212,stroke:#f7931a,color:#fff
    classDef ctb fill:#123d31,stroke:#d4af37,color:#fff
    class BW,BN,BM,BL btc
    class CW,CN,CM,CL,CI ctb
```

## 4. Supply visual

```mermaid
pie title CTB maximum supply allocation
    "PoW mining allocation — 55M" : 55
    "Locked Pioneer allocation — 30M" : 30
```

## 5. Türkçe değerlendirme

CTB, Bitcoin'in bağımsız PoW blockchain yaklaşımından yararlanır fakat ayrı bir Genesis, ayrı yerel para birimi ve farklı arz dağılımına sahiptir. 150 saniyelik hedef blok süresi, Bitcoin'in 600 saniyelik hedefinin dörtte biridir; bu gerçek ağ hızı veya güvenlik üstünlüğü anlamına gelmez.

CTB'nin tamamlanmış farklılıkları; bağımsız yerel zincir, kendi madencilik ödülü, 85 milyon arz politikası, şifreli cüzdan, Windows Solo Mining ve üç düğümde doğrulanan V7 sonrası blok üretimidir. V7 yazılım modüllerinin kurulması da mimari farktır; canlı finans fonksiyonlarıyla eş tutulmaz.

Bitcoin'in ağ güvenliği, bağımsız düğüm ekosistemi, hash gücü, tarihsel dayanıklılığı ve benimsenmesi CTB'nin erken döneminden çok daha olgundur. CTB'nin farklı olması Bitcoin'den daha güvenli, hızlı veya değerli olduğunun kanıtı değildir.

## Sources and evidence

- [Bitcoin developer guide — blockchain and consensus](https://developer.bitcoin.org/devguide/block_chain.html)
- [Bitcoin mining parameters](https://help.blockstream.com/education/mining/mining-basics/how-does-bitcoin-mining-work)
- [Bitcoin supply schedule](https://help.blockstream.com/education/economics/bitcoin-economics/why-is-the-bitcoin-supply-limited)
- [CTB completed milestone evidence](../ROADMAP.md)
- [CTB system architecture](ARCHITECTURE.md)
- Bitcoin logo: [Wikimedia Commons, Bitcoin.svg](https://commons.wikimedia.org/wiki/File:Bitcoin.svg), public-domain text logo; potential trademark restrictions apply. Used for identification, not affiliation.

CTB figures come from project operator outputs and design records; they are not independently audited. No investment, performance or security guarantee.
