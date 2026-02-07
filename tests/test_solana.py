from src.chains.solana import generate_solana_wallet 

def test_solana_wallet():
    wallet = generate_solana_wallet()
    assert wallet.chain == "solana"
    assert len(wallet.address) > 0 
    assert len(wallet.private_key) > 0 