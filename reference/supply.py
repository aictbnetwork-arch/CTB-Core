"""Reference supply arithmetic only; not consensus code."""
UNIT = 100_000_000
MAX_SUPPLY = 85_000_000 * UNIT
PIONEER = 30_000_000 * UNIT
POW_CAP = 55_000_000 * UNIT
INITIAL = 25 * UNIT
INTERVAL = 1_100_000


def subsidy(index: int) -> int:
    if type(index) is not int or index < 0:
        raise ValueError('index must be a nonnegative integer')
    era = index // INTERVAL
    return 0 if era >= INITIAL.bit_length() else INITIAL >> era


def issued_after(blocks: int) -> int:
    if type(blocks) is not int or blocks < 0:
        raise ValueError('blocks must be a nonnegative integer')
    full, partial = divmod(blocks, INTERVAL)
    total = sum((INITIAL >> era) * INTERVAL for era in range(min(full, INITIAL.bit_length())))
    return total + partial * subsidy(full * INTERVAL)
