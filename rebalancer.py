"""
CryptoPulse - Rebalancing Advisor
"""


# Ideal allocation templates by risk tolerance
ALLOCATIONS = {
    "conservative": {
        "store_of_value": 30,
        "stablecoin": 30,
        "layer1": 25,
        "layer2": 10,
        "other": 5,
    },
    "medium": {
        "store_of_value": 20,
        "stablecoin": 20,
        "layer1": 30,
        "layer2": 20,
        "other": 10,
    },
    "aggressive": {
        "store_of_value": 10,
        "stablecoin": 10,
        "layer1": 30,
        "layer2": 25,
        "other": 25,
    },
}


class RebalanceAdvisor:
    """Suggests portfolio rebalancing actions."""

    def __init__(self, risk_tolerance="medium"):
        self.risk_tolerance = risk_tolerance
        self.target_allocation = ALLOCATIONS.get(risk_tolerance, ALLOCATIONS["medium"])

    def suggest(self, holdings, risks=None):
        """
        Generate rebalancing suggestions.

        Args:
            holdings: List of holding dicts
            risks: Dict of token risk analyses

        Returns:
            List of suggestion dicts
        """
        if not holdings:
            return [{"action": "INFO", "token": "N/A", "reason": "No holdings to rebalance"}]

        suggestions = []
        total_value = sum(h.get("value_usd", 0) for h in holdings)

        if total_value == 0:
            return [{"action": "INFO", "token": "N/A", "reason": "Portfolio value is $0"}]

        # Calculate current allocation by category
        category_values = {}
        for h in holdings:
            cat = "other"
            if risks and h["token"] in risks:
                cat = risks[h["token"]].get("category", "other")
            category_values[cat] = category_values.get(cat, 0) + h.get("value_usd", 0)

        current_pct = {cat: val / total_value * 100 for cat, val in category_values.items()}

        # Compare with target
        for cat, target in self.target_allocation.items():
            current = current_pct.get(cat, 0)
            diff = target - current

            if diff > 10:
                suggestions.append({
                    "action": f"BUY {cat.upper()}",
                    "token": cat,
                    "reason": f"Underweight by {diff:.1f}% (current {current:.1f}% → target {target}%)"
                })
            elif diff < -10:
                suggestions.append({
                    "action": f"SELL {cat.upper()}",
                    "token": cat,
                    "reason": f"Overweight by {abs(diff):.1f}% (current {current:.1f}% → target {target}%)"
                })

        # Risk-based suggestions
        if risks:
            for token, risk in risks.items():
                if risk["score"] >= 8:
                    suggestions.append({
                        "action": "SELL",
                        "token": token,
                        "reason": f"Very high risk ({risk['score']}/10) - consider exiting"
                    })
                elif risk["score"] >= 6:
                    suggestions.append({
                        "action": "REDUCE",
                        "token": token,
                        "reason": f"High risk ({risk['score']}/10) - consider taking profits"
                    })

        if not suggestions:
            suggestions.append({
                "action": "HOLD",
                "token": "ALL",
                "reason": "Portfolio is well-balanced, no changes needed"
            })

        return suggestions

