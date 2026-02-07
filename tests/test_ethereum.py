from src.chains.ethereum import generate_ethereum_wallet

def test_ethereum_wallet():
    wallet = generate_ethereum_wallet()
    assert wallet.chain == "ethereum"
    assert wallet.address.startswith("0x")
    assert len(wallet.private_key) > 0 