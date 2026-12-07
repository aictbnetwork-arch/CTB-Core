<p align="center"><img src="../assets/ctb-logo.jpg" width="130" alt="CTB Network logo"></p>

# CTB Network — System architecture

**CTBV7 · 7 December 2026 · confirmed project snapshot at block 606**

## 1. Operational native blockchain

```mermaid
flowchart TB
    U["👤 CTB user"] --> W["🔐 Encrypted CTB wallet"]
    W --> S["✍️ Local transaction signer"]
    S --> T["📨 Signed CTB transaction"]
    M["⛏️ Windows Solo Mining"] --> N["🖥️ Windows CTB node"]
    T --> N
    N <-->|"Block synchronization"| G["🌐 GoldDTrader node"]
    N <-->|"Block synchronization"| B["🌐 MyBirdFarm node"]
    G <-->|"Observed chain agreement"| B
    N --> C["⛓️ SHA-256d PoW · UTXO · Chainwork"]
    G --> C
    B --> C
    C --> L["📚 Validated blockchain ledger"]
    L --> Q["🔎 Block, balance and health queries"]
    L --> R["💰 25 CTB block subsidy"]
    N -.-> A["🛡️ AutoSync / Fork Guardian and backups"]
    G -.-> A
    B -.-> A
    classDef core fill:#123d31,stroke:#32c48d,color:#fff
    classDef gold fill:#49391c,stroke:#d4af37,color:#fff
    class N,G,B,C,L core
    class W,M,R gold
```

The arrows are a logical system schematic, not a live network topology capture. Matching node tips establish observed agreement, not separate ownership or proven decentralized operation.

| Layer | Function |
|---|---|
| Wallet and signer | Personal address, encrypted key storage, signed native CTB transfers |
| Mining | SHA-256d nonce search and block template processing |
| Consensus | Target checks, chainwork and native transaction validation |
| Network | Windows, GoldDTrader and MyBirdFarm node services and block synchronization |
| Ledger | Persistent block history, balances and native issuance |
| Query | Block, health and balance APIs |
| Operations | AutoSync, Fork Guardian and backups |

## 2. Supply architecture

```mermaid
flowchart TD
    A["CTB maximum supply · 85,000,000"] --> M["⛏️ PoW cap · 55,000,000"]
    A --> P["🔒 Pioneer reserve · 30,000,000"]
    M --> I["Issued at block 606 · 15,150 CTB"]
    M --> K["Remaining PoW capacity · 54,984,850 CTB"]
    classDef gold fill:#49391c,stroke:#d4af37,color:#fff
    classDef green fill:#123d31,stroke:#32c48d,color:#fff
    class A,P gold
    class M,I,K green
```

The figures are native-chain issuance and allocation figures, not market capitalization or circulating supply estimates.

## 3. V7 installed software map

```mermaid
flowchart TB
    W["🌐 Unified web wallet files"] --> API["🔌 CTB API / routing"]
    API --> CORE["⛓️ CTB V7 core"]
    CORE --- AS["🪙 Asset transaction / wallet modules"]
    CORE --- OR["📋 Order rules / matching modules"]
    CORE --- PL["💧 Pool rules / pool wallet modules"]
    CORE --- MM["⚙️ Market maker / reference price modules"]
    CORE --- BR["🔗 Bridge rules / cryptography modules"]
    CORE --- EX["🔎 Asset explorer modules"]
    classDef core fill:#123d31,stroke:#32c48d,color:#fff
    classDef module fill:#343022,stroke:#d4af37,color:#fff
    class CORE,API core
    class W,AS,OR,PL,MM,BR,EX module
```

This diagram is a **software installation inventory**, not a representation of live financial execution. It records the completed deployment of the named files, without claiming that all module functions are operational.

## 4. Native transaction and block lifecycle

```mermaid
sequenceDiagram
    participant W as CTB Wallet
    participant N as CTB Node
    participant M as PoW Miner
    participant P as Peer Nodes
    W->>N: Submit signed native CTB transaction
    N->>N: Validate transaction
    M->>N: Request next block template
    N-->>M: Template and target
    M->>M: SHA-256d proof-of-work search
    M->>N: Submit candidate block
    N->>N: Verify and append valid block
    N->>P: Synchronize chain
    P->>P: Validate chain state
    W->>N: Query confirmed balance
    N-->>W: Updated chain-based balance
```

## 5. Reported acceptance evidence

| Item | Observed |
|---|---|
| Native transfer | Confirmed at block 502 (project report) |
| Pre-upgrade height | 604 |
| Post-upgrade height | 606 |
| Native issuance | 15,150 CTB |
| Post-upgrade production | 2 blocks / 50 CTB |
| Node agreement | 3 / 3, matching tip and cumulative work |

[Completed milestones](../ROADMAP.md) · [Bitcoin comparison](BITCOIN-COMPARISON.md)

The CTB logo is the repository's existing project logo; module pictograms are schematic labels. The diagrams describe project-reported operation and installed software, not an independent security audit or a publication of the production source.

## 6. Independent validating-node preview

```mermaid
flowchart LR
    A[GoldDTrader HTTPS seed] --> V[Independent V7 verifier]
    B[MyBirdFarm HTTPS seed] --> V
    P[Operator-selected compatible HTTPS peer] --> V
    V --> C[Local PoW and transaction validation]
    C --> D[Independent SQLite blockchain]
    D --> Q[Local read-only API]
```

[Download](../releases/CTB-Full-Node-V7-Preview.zip) · [Source and installation](../node-preview/README.md). This is a read-only preview with offline acceptance tests; the diagram does not claim observed independent internet peers or unrestricted P2P gossip.
