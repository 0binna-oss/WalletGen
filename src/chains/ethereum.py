from eth_account import Account
from src.types.wallet import Wallet

def generate_ethereum_wallet() -> Wallet:
    acct = Account.create()
    address = acct.address
    private_key = acct.key.hex()
    return Wallet(chain="ethereum", address=address, private_key=private_key)