"""Explicit opt-in local CPU mining example."""
import argparse
from hashlib import sha256
from .core import Chain, mine
from reference.supply import UNIT


def main():
    parser = argparse.ArgumentParser(description="CTB local proof-of-work demo; no real coins.")
    parser.add_argument("--blocks", type=int, default=3, choices=range(1, 11))
    args = parser.parse_args()
    chain = Chain()
    recipient = sha256(b"CTB local example recipient; not a wallet").digest()
    for _ in range(args.blocks):
        block = mine(chain.template(recipient))
        chain.append(block)
        print(f"block={block.height} nonce={block.nonce} hash={block.digest().hex()} reward_units={block.reward}")
    Chain.replay(chain.blocks)
    print(f"Verified {len(chain.blocks)} local blocks; experimental issuance: {chain.issued / UNIT:.8f} units. No monetary value.")


if __name__ == "__main__":
    main()
