"""Mainnet extends the accepted candidate history through the cutover checkpoint."""
NETWORK = "ctb-mainnet-v1"
CANDIDATE = "ctb-mainnet-candidate-v1"
CHECKPOINT_HEIGHT = 11
CHECKPOINT = "0007b6b12560c11b99728115fd9c2964e2697d46fe504e336a14638db328c689"
GENESIS = "009a0823e7d9e93fffb021a5c4b72246190d75862a9cd8af8918dafba8ec72a1"

def chain_id(height):
    return CANDIDATE if height <= CHECKPOINT_HEIGHT else NETWORK

def check_boundary(height, digest, parent):
    if height == CHECKPOINT_HEIGHT and digest != CHECKPOINT:
        raise ValueError("candidate checkpoint mismatch")
    if height == CHECKPOINT_HEIGHT + 1 and parent != CHECKPOINT:
        raise ValueError("mainnet must extend the checkpoint")

def check_peer(info):
    if (info.get("network"), info.get("genesis"), info.get("checkpoint")) != (NETWORK, GENESIS, CHECKPOINT):
        raise ValueError("wrong chain or activation checkpoint")
