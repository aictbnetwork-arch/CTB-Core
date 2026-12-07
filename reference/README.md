# Historical reference supply arithmetic

> This model is preserved for reproducibility. The current native-chain supply configuration and reported issuance at block 606 are recorded in [TOKENOMICS.md](../TOKENOMICS.md). The reference halving schedule is not evidence of the deployed long-term emission rule.

This small executable model checks the proposed subsidy schedule. It is not a node, consensus implementation, wallet, mining software or on-chain proof of supply. Run with Python 3:

```sh
python -m unittest discover -s reference -v
```

Subsidy index 0 means the first subsidy-bearing block; genesis allocation mapping remains undecided. With eight decimal places, 25 CTB initial reward and 1,100,000-block halvings, integer truncation gives 54,999,999.879 CTB in cumulative PoW subsidies (0.121 CTB below the 55 million ceiling). No extra issuance is assumed. Any decision to allocate the residual requires explicit reviewed consensus rules. The 85 million maximum policy is unchanged.

Five tests cover allocation arithmetic, halving boundary, lifetime cap, invalid inputs and cumulative accounting.
