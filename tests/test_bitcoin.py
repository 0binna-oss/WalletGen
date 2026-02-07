from src.chains.bitcoin import generate_bitcoin_wallet

def test_bitcoin_wallet():
    wallet = generate_bitcoin_wallet()
    assert wallet.chain == "bitcoin"
    assert wallet.address.startswith("1") or wallet.address.startswith("3")
    assert len(wallet.private_key) > 0 