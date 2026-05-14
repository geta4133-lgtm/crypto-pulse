"""
CryptoPulse - AI Risk Analysis Engine
"""

import json
from datetime import datetime


# Risk factors database (simplified)
RISK_DB = {
    "ETH": {
        "base_score": 1.5,
        "category": "layer1",
        "liquidity": "very_high",
        "audit_status": "fully_audited",
        "summary": "Blue chip L1, extremely low risk"
    },
    "BTC": {
        "base_score": 1.0,
        "category": "store_of_value",
        "liquidity": "very_high",
        "audit_status": "n/a",
        "summary": "Store of value, lowest risk asset"
    },
    "SOL": {
        "base_score": 3.5,
        "category": "layer1",
        "liquidity": "high",
        "audit_status": "audited",
        "summary": "High-performance L1, moderate risk due to past outages"
    },
    "USDC": {
        "base_score": 1.0,
        "category": "stablecoin",
        "liquidity": "very_high",
        "audit_status": "fully_audited",
        "summary": "Fully backed stablecoin, minimal risk"
    },
    "USDT": {
        "base_score": 2.5,
        "category": "stablecoin",
        "liquidity": "very_high",
        "audit_status": "partially_audited",
        "summary": "Most liquid stablecoin, some transparency concerns"
    },
    "ARB": {
        "base_score": 4.0,
        "category": "layer2",
        "liquidity": "medium",
        "audit_status": "audited",
        "summary": "Arbitrum governance token, L2 with growing ecosystem"
    },
    "OP": {
        "base_score": 4.0,
        "category": "layer2",
        "liquidity": "medium",
        "audit_status": "audited",
        "summary": "Optimism governance token, OP Stack ecosystem"
    },
    "MATIC": {
        "base_score": 3.5,
        "category": "layer2",
        "liquidity": "high",
        "audit_status": "audited",
        "summary": "Polygon PoS, transitioning to POL"
    },
}


class RiskAnalyzer:
    """Analyzes portfolio risk using multiple factors."""

    def __init__(self, model="rule_based"):
        self.model = model
        self.analysis_timestamp = None

    def analyze(self, holdings):
        """
        Analyze risk for each holding.

        Args:
            holdings: List of holding dicts

        Returns:
            Dict of token -> risk analysis
        """
        self.analysis_timestamp = datetime.now()
        results = {}

        for h in holdings:
            token = h["token"]
            risk_data = RISK_DB.get(token, {
                "base_score": 7.0,
                "category": "unknown",
                "liquidity": "unknown",
                "audit_status": "unaudited",
                "summary": "Unknown token - high risk, DYOR"
            })

            # Adjust score based on market conditions
            score = risk_data["base_score"]
            change_24h = h.get("change_24h", 0)

            # Volatility adjustment
            if abs(change_24h) > 10:
                score = min(10, score + 2)
            elif abs(change_24h) > 5:
                score = min(10, score + 1)

            # Concentration risk
            value = h.get("value_usd", 0)
            if value > 10000:
                score = min(10, score + 0.5)

            results[token] = {
                "score": round(score, 1),
                "category": risk_data["category"],
                "liquidity": risk_data["liquidity"],
                "audit_status": risk_data["audit_status"],
                "summary": risk_data["summary"],
                "volatility_24h": change_24h,
                "recommendation": self._get_recommendation(score)
            }

        return results

    def portfolio_risk_score(self, holdings, risks=None):
        """Calculate overall portfolio risk score (weighted average)."""
        if risks is None:
            risks = self.analyze(holdings)

        total_value = sum(h.get("value_usd", 0) for h in holdings)
        if total_value == 0:
            return 0

        weighted_score = sum(
            risks[h["token"]]["score"] * h["value_usd"] / total_value
            for h in holdings
            if h["token"] in risks
        )
        return round(weighted_score, 1)

    def diversification_score(self, holdings):
        """Score portfolio diversification (0-10, higher = better)."""
        if len(holdings) <= 1:
            return 1.0

        total = sum(h.get("value_usd", 0) for h in holdings)
        if total == 0:
            return 0

        # Calculate Herfindahl index (lower = more diversified)
        shares = [h["value_usd"] / total for h in holdings]
        hhi = sum(s ** 2 for s in shares)

        # Convert to 0-10 scale (1/n HHI means perfect diversification)
        n = len(holdings)
        min_hhi = 1 / n  # perfectly equal
        max_hhi = 1.0    # all in one

        if max_hhi == min_hhi:
            return 10.0

        diversification = 10 * (1 - (hhi - min_hhi) / (max_hhi - min_hhi))
        return round(max(0, min(10, diversification)), 1)

    def _get_recommendation(self, score):
        """Get recommendation based on risk score."""
        if score < 2:
            return "HOLD - Low risk, core position"
        elif score < 4:
            return "HOLD - Moderate risk, monitor regularly"
        elif score < 6:
            return "WATCH - Consider reducing position"
        elif score < 8:
            return "REDUCE - High risk, take profits"
        else:
            return "EXIT - Very high risk, reconsider position"


