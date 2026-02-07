from dataclasses import dataclass 

@dataclass
class Wallet:
    chain: str 
    address: str 
    private_key: str 