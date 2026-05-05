"""
CryptoPulse - Chain configurations
"""

CHAINS = {
    "ethereum": {
        "name": "Ethereum",
        "chain_id": 1,
        "rpc": "https://eth.llamarpc.com",
        "explorer": "https://etherscan.io",
        "native_token": "ETH",
    },
    "solana": {
        "name": "Solana",
        "chain_id": 0,
        "rpc": "https://api.mainnet-beta.solana.com",
        "explorer": "https://solscan.io",
        "native_token": "SOL",
    },
    "arbitrum": {
        "name": "Arbitrum One",
        "chain_id": 42161,
        "rpc": "https://arb1.arbitrum.io/rpc",
        "explorer": "https://arbiscan.io",
        "native_token": "ETH",
    },
    "optimism": {
        "name": "Optimism",
        "chain_id": 10,
        "rpc": "https://mainnet.optimism.io",
        "explorer": "https://optimistic.etherscan.io",
        "native_token": "ETH",
    },
    "polygon": {
        "name": "Polygon",
        "chain_id": 137,
        "rpc": "https://polygon-rpc.com",
        "explorer": "https://polygonscan.com",
        "native_token": "MATIC",
    },
    "base": {
        "name": "Base",
        "chain_id": 8453,
        "rpc": "https://mainnet.base.org",
        "explorer": "https://basescan.org",
        "native_token": "ETH",
    },
    "bitcoin": {
        "name": "Bitcoin",
        "chain_id": 0,
        "rpc": "",
        "explorer": "https://blockstream.info",
        "native_token": "BTC",
    },
}


def get_chain(chain_name):
    """Get chain config by name."""
    return CHAINS.get(chain_name.lower())


def list_chains():
    """List all supported chains."""
    return list(CHAINS.keys())
