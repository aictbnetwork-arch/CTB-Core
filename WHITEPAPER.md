# CTB technical design — draft 0.1

## Architecture
An independent UTXO-based Layer 1 network is the proposed foundation. Evaluate a maintained open-source codebase, isolate network identifiers and genesis parameters, and implement deterministic validation of blocks and transactions. No privileged minting or administrative bypass should exist in consensus.

## Mining
RandomX is the candidate PoW algorithm. Evaluate CPU accessibility, memory requirements, verification cost, rented hashpower and botnet risks. Test an ASERT-like difficulty adjustment and 150-second target interval before freezing parameters. Faster blocks do not guarantee stronger security.

## TITAN security
Use established cryptography rather than custom primitives. Evaluate Schnorr plus ML-DSA (FIPS 204) hybrid signatures, with explicit signing domains, size limits and deterministic verification. Guardian AI is a proposed external monitoring layer, not a consensus authority. Evaluate denial-of-service, reorganization, eclipse and key-compromise risks.

## Supply and migration
See TOKENOMICS.md. Pioneer rewards are off-chain; migration requires an auditable snapshot, reconciliation, independently reviewed distribution rules and duplicate-claim protection. No live mainnet supply is represented by this draft.

## Launch gates
Reproducible builds, unit and integration tests, independent nodes, testnet, threat modeling, fuzzing, independent audit and documented remediation precede mainnet. A calendar target cannot override these gates.

## Technical references
- Bitcoin whitepaper: https://bitcoin.org/bitcoin.pdf
- Bitcoin Core: https://github.com/bitcoin/bitcoin
- RandomX: https://github.com/tevador/RandomX
- ML-DSA: https://csrc.nist.gov/pubs/fips/204/final

This is a design draft, not an implementation or audit report.
