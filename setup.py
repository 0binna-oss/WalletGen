from setuptools import setup, find_packages 

setup(
    name="WalletGen",
    version="0.1.0",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "bitcoinlib"
        "eth-account"
        "solana"
    ],
    author="Richard",
    description="A tool for generating wallets addresses for various chains",
)