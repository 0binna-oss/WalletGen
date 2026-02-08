from src.wallet_factory import generate_wallet 
from src.config.chains import SUPPORTED_CHAINS 

def main():
    print("Supported chains:", SUPPORTED_CHAINS)
    chain = input("Enter chain name: ").strip().lower()
    if chain not in SUPPORTED_CHAINS:
        print("Unsupported chain.")
        return 
    wallet = generate_wallet(chain) 
    if wallet is None:
        print("Wallet generation failed or wallet already exists.")
        return 
    print(f"Generated {chain} wallet:")
    print(f"Address: {wallet.address}")
    print(f"Private Key: {wallet.private_key}")

if __name__ == "__main__":
    main()