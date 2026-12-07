"""Candidate monetary rules: locked, undistributed reserve and capped mining. Not mainnet activated."""
UNIT=100_000_000
MAX_SUPPLY=85_000_000*UNIT
PIONEER_RESERVE=30_000_000*UNIT
MINING_CAP=55_000_000*UNIT
INITIAL_SUBSIDY=25*UNIT
HALVING_INTERVAL=1_100_000
TARGET_SECONDS=150

def subsidy(height):
    """Height here is the zero-based mining index, excluding allocation genesis."""
    if type(height) is not int or height<0:raise ValueError('invalid mining index')
    return INITIAL_SUBSIDY >> (height//HALVING_INTERVAL) if height//HALVING_INTERVAL<INITIAL_SUBSIDY.bit_length() else 0

def issuance_before(height):
    if type(height) is not int or height<0:raise ValueError('invalid mining index')
    n,tail=divmod(height,HALVING_INTERVAL)
    return HALVING_INTERVAL*sum(INITIAL_SUBSIDY>>i for i in range(min(n,INITIAL_SUBSIDY.bit_length())))+tail*subsidy(height)

def validate_coinbase(height, amount, fees):
    """Fees are existing coins, not issuance. Caller must validate all spent inputs."""
    if type(amount) is not int or type(fees) is not int or not 0<=fees<=MAX_SUPPLY or not 0<=amount<=MAX_SUPPLY:raise ValueError('invalid amount')
    allowed=subsidy(height)
    if issuance_before(height)+allowed>MINING_CAP or amount>allowed+fees:raise ValueError('excess issuance')
    return True

if __name__=='__main__':
    issued=issuance_before(INITIAL_SUBSIDY.bit_length()*HALVING_INTERVAL)
    print('Mining schedule base units:',issued,'of',MINING_CAP)
    print('Unissued rounding remainder:',MINING_CAP-issued)
    print('Launch disabled: reference rules only.')
