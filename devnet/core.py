"""Local-only coinbase block validation with real SHA-256d proof of work.

No peer networking, signatures, transfers, persistent ledger or real-value use.
"""
from dataclasses import dataclass, replace
from hashlib import sha256
from struct import pack
from reference.supply import subsidy, POW_CAP

DOMAIN = b"CTB-LOCAL-POW-V1\x00"
TARGET = (1 << 244) - 1  # Fixed, low development difficulty.
GENESIS_PARENT = bytes(32)  # Local sentinel, not mainnet genesis hash.
MAX_U64 = (1 << 64) - 1
MAX_HEIGHT = (1 << 32) - 1


def uint(value, maximum):
    return type(value) is int and 0 <= value <= maximum


def hash32(value):
    return type(value) is bytes and len(value) == 32


@dataclass(frozen=True, slots=True)
class Block:
    height: int
    previous: bytes
    recipient: bytes
    reward: int
    nonce: int = 0

    def encode(self) -> bytes:
        if not (uint(self.height, MAX_HEIGHT) and hash32(self.previous)
                and hash32(self.recipient) and self.recipient != bytes(32)
                and uint(self.reward, MAX_U64) and uint(self.nonce, MAX_U64)):
            raise ValueError("invalid block field")
        return DOMAIN + pack(">I", self.height) + self.previous + self.recipient + pack(">QQ", self.reward, self.nonce)

    def digest(self) -> bytes:
        return sha256(sha256(self.encode()).digest()).digest()

    def valid_work(self) -> bool:
        return int.from_bytes(self.digest(), "big") <= TARGET


class Chain:
    def __init__(self):
        self._blocks = []
        self._issued = 0

    @property
    def blocks(self):
        return tuple(self._blocks)

    @property
    def issued(self):
        return self._issued

    @property
    def tip(self):
        return self._blocks[-1].digest() if self._blocks else GENESIS_PARENT

    def template(self, recipient):
        candidate = Block(len(self._blocks), self.tip, recipient, subsidy(len(self._blocks)))
        candidate.encode()
        return candidate

    def append(self, block):
        if type(block) is not Block:
            raise ValueError("unsupported block or transaction")
        block.encode()
        if block.height != len(self._blocks) or block.previous != self.tip:
            raise ValueError("invalid chain position")
        if block.reward != subsidy(block.height) or self._issued + block.reward > POW_CAP:
            raise ValueError("invalid subsidy")
        if not block.valid_work():
            raise ValueError("insufficient proof of work")
        self._blocks.append(block)
        self._issued += block.reward

    @classmethod
    def replay(cls, blocks):
        chain = cls()
        for block in blocks:
            chain.append(block)
        return chain


def mine(template: Block, max_attempts=200_000) -> Block:
    if not uint(max_attempts, 1_000_000) or not max_attempts:
        raise ValueError("attempt budget out of range")
    template.encode()
    for nonce in range(template.nonce, min(template.nonce + max_attempts, MAX_U64 + 1)):
        candidate = replace(template, nonce=nonce)
        if candidate.valid_work():
            return candidate
    raise RuntimeError("attempt budget exhausted")
