import base58 
from nacl.signing import SigningKey
from src.types.wallet import Wallet 

def generate_solana_wallet() -> Wallet:
    # Generate a random signing key (Ed25519)
    signing_key = SigningKey.generate()
    verify_key = signing_key.verify_key
    
    address = base58.b58encode(verify_key.encode()).decode()
    private_key = base58.b58encode(signing_key.encode() + verify_key.encode()).decode()
    
    return Wallet(chain="solana", address=address, private_key=private_key) 