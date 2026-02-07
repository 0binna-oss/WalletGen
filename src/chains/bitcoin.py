from bitcoinlib.wallets import Wallet as BitcoinLibWallet 
from src.types.wallet import Wallet 

def generate_bitcoin_wallet() -> Wallet:
    w = BitcoinLibWallet.create('TemporaryWallet', network='bitcoin')
    address = w.get_key().address
    private_key = w.get_key().wif
    w.delete()
    return Wallet(chain="bitcoin", address=address, private_key=private_key)