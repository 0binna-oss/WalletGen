from src.chains.bitcoin import generate_bitcoin_wallet 
from src.chains.ethereum import generate_ethereum_wallet
from src.chains.solana import generate_solana_wallet
from src.types.wallet import Wallet 

def generate_wallet(chain: str) -> Wallet:
    if chain == "bitcoin":
        return generate_bitcoin_wallet()
    elif chain == "ethereum":
        return generate_ethereum_wallet()
    elif chain == "solana":
        return generate_solana_wallet()
    else:
        raise ValueError(f"Unsuported chain: {chain}") 