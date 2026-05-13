"""
CryptoPulse - Portfolio tracking and aggregation
"""

import json
from datetime import datetime


# Demo data for when no API keys are configured
DEMO_HOLDINGS = [
    {"token": "ETH", "chain": "ethereum", "amount": 2.5, "value_usd": 8750.00, "change_24h": 2.3},
    {"token": "SOL", "chain": "solana", "amount": 45.0, "value_usd": 6750.00, "change_24h": -1.2},
    {"token": "BTC", "chain": "bitcoin", "amount": 0.05, "value_usd": 5125.00, "change_24h": 0.8},
    {"token": "USDC", "chain": "ethereum", "amount": 1000.0, "value_usd": 1000.00, "change_24h": 0.01},
    {"token": "ARB", "chain": "arbitrum", "amount": 500.0, "value_usd": 450.00, "change_24h": 5.7},
]


class Wallet:
    """Represents a single wallet on a specific chain."""

    def __init__(self, address, chain="ethereum"):
        self.address = address
        self.chain = chain
        self.holdings = []

    def __repr__(self):
        return f"Wallet({self.address[:8]}...{self.address[-4:]}, {self.chain})"


class Portfolio:
    """Tracks multiple wallets and aggregates holdings."""

    def __init__(self):
        self.wallets = []
        self._holdings_cache = None

    def add_wallet(self, address, chain="ethereum"):
        """Add a wallet to track."""
        wallet = Wallet(address, chain)
        self.wallets.append(wallet)
        return wallet

    def remove_wallet(self, address):
        """Remove a wallet by address."""
        self.wallets = [w for w in self.wallets if w.address != address]

    def fetch_holdings(self, use_demo=True):
        """
        Fetch holdings from all wallets.

        Args:
            use_demo: If True, return demo data (no API keys needed)

        Returns:
            List of holding dicts with token, chain, amount, value_usd, change_24h
        """
        if use_demo:
            self._holdings_cache = DEMO_HOLDINGS
            return DEMO_HOLDINGS

        # In production, this would call blockchain APIs
        # For now, return demo data
        all_holdings = []
        for wallet in self.wallets:
            # TODO: Implement real API calls per chain
            pass

        self._holdings_cache = all_holdings if all_holdings else DEMO_HOLDINGS
        return self._holdings_cache

    def total_value(self):
        """Get total portfolio value in USD."""
        holdings = self._holdings_cache or self.fetch_holdings()
        return sum(h.get("value_usd", 0) for h in holdings)

    def allocation_percentages(self):
        """Get percentage allocation per token."""
        holdings = self._holdings_cache or self.fetch_holdings()
        total = self.total_value()
        if total == 0:
            return {}
        return {
            h["token"]: round(h["value_usd"] / total * 100, 2)
            for h in holdings
        }

    def top_holdings(self, n=5):
        """Get top N holdings by value."""
        holdings = self._holdings_cache or self.fetch_holdings()
        return sorted(holdings, key=lambda x: x.get("value_usd", 0), reverse=True)[:n]

    def to_dict(self):
        """Serialize portfolio to dict."""
        return {
            "wallets": [{"address": w.address, "chain": w.chain} for w in self.wallets],
            "total_value": self.total_value(),
            "holdings_count": len(self._holdings_cache or []),
            "timestamp": datetime.now().isoformat()
        }

