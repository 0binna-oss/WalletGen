from bitcoinlib.wallets import Wallet, WalletError, wallet_exists 
from src.types.wallet import Wallet

def generate_bitcoin_wallet():
    wallet_name = 'TemporaryWallet'
    try:
        if wallet_exists(wallet_name):
            print(f"Wallet '{wallet_name}' already exist. please remove it or use a different name.")
            return None 

        # create a new wallet
        new_wallet = Wallet.create(wallet_name, network='bitcoin')
        return new_wallet 
    except WalletError as e:
        print(f"Error: {e}")
        return None 