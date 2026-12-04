"""Bounded, opt-in CPU mining for the local CTB development chain."""
from dataclasses import dataclass, replace
from threading import Event
from time import monotonic
from hashlib import sha256
from devnet.core import Chain, TARGET, MAX_U64

MODES = {"eco": 0.20, "balanced": 0.50, "turbo": 0.85}


@dataclass(frozen=True)
class Stats:
    hashes: int
    elapsed: float
    blocks: int
    issued_units: int
    reason: str = "running"

    @property
    def hashrate(self):
        return self.hashes / self.elapsed if self.elapsed > 0 else 0.0


def run(stop: Event, mode="eco", seconds=30, max_blocks=10, report=lambda s: None):
    """Run on a single worker; report measured wall-clock rate, including rests."""
    if mode not in MODES or type(seconds) is not int or not 1 <= seconds <= 300:
        raise ValueError("invalid mode or session duration")
    if type(max_blocks) is not int or not 1 <= max_blocks <= 100:
        raise ValueError("invalid block limit")
    chain = Chain()
    recipient = sha256(b"CTB TITAN local test recipient; not a wallet").digest()
    block = chain.template(recipient)
    nonce = 0
    hashes = 0
    start = monotonic()
    deadline = start + seconds
    next_report = start + 0.5
    duty = MODES[mode]
    reason = "time limit"
    while not stop.is_set() and monotonic() < deadline:
        window = monotonic()
        until = min(window + 0.10 * duty, deadline)
        while not stop.is_set() and monotonic() < until:
            candidate = replace(block, nonce=nonce)
            digest = candidate.digest()
            hashes += 1
            if int.from_bytes(digest, "big") <= TARGET:
                chain.append(candidate)
                if len(chain.blocks) >= max_blocks:
                    reason = "block limit"
                    break
                block = chain.template(recipient)
                nonce = 0
            elif nonce == MAX_U64:
                reason = "nonce exhausted"
                break
            else:
                nonce += 1
        now = monotonic()
        if now >= next_report:
            report(Stats(hashes, now - start, len(chain.blocks), chain.issued))
            next_report = now + 0.5
        if reason in ("block limit", "nonce exhausted"):
            break
        stop.wait(max(0.0, min(window + 0.10, deadline) - monotonic()))
    if stop.is_set():
        reason = "stopped"
    Chain.replay(chain.blocks)
    stats = Stats(hashes, monotonic() - start, len(chain.blocks), chain.issued, reason)
    report(stats)
    return stats
