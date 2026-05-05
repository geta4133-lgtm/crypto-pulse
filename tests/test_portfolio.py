"""
CryptoPulse - Tests
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from portfolio import Portfolio
from analyzer import RiskAnalyzer
from rebalancer import RebalanceAdvisor
from report import ReportGenerator


def test_portfolio_creation():
    """Test portfolio can be created and wallets added."""
    p = Portfolio()
    assert len(p.wallets) == 0

    p.add_wallet("0x1234567890abcdef")
    assert len(p.wallets) == 1
    assert p.wallets[0].chain == "ethereum"

    p.add_wallet("solana_address", "solana")
    assert len(p.wallets) == 2
    print("  ✅ Portfolio creation")


def test_portfolio_holdings():
    """Test fetching holdings."""
    p = Portfolio()
    p.add_wallet("0x1234")
    holdings = p.fetch_holdings(use_demo=True)
    assert len(holdings) > 0
    assert all("token" in h for h in holdings)
    assert all("value_usd" in h for h in holdings)
    print("  ✅ Portfolio holdings")


def test_risk_analyzer():
    """Test risk analysis."""
    holdings = [
        {"token": "ETH", "value_usd": 5000, "change_24h": 2.0},
        {"token": "SOL", "value_usd": 2000, "change_24h": -3.0},
    ]
    analyzer = RiskAnalyzer()
    risks = analyzer.analyze(holdings)

    assert "ETH" in risks
    assert "SOL" in risks
    assert risks["ETH"]["score"] < risks["SOL"]["score"]  # ETH safer than SOL
    print("  ✅ Risk analyzer")


def test_diversification_score():
    """Test diversification calculation."""
    analyzer = RiskAnalyzer()

    # Single holding = low diversification
    single = [{"token": "ETH", "value_usd": 10000, "change_24h": 0}]
    score1 = analyzer.diversification_score(single)
    assert score1 < 3

    # Multiple equal holdings = high diversification
    multi = [
        {"token": "ETH", "value_usd": 2000, "change_24h": 0},
        {"token": "BTC", "value_usd": 2000, "change_24h": 0},
        {"token": "SOL", "value_usd": 2000, "change_24h": 0},
        {"token": "USDC", "value_usd": 2000, "change_24h": 0},
        {"token": "ARB", "value_usd": 2000, "change_24h": 0},
    ]
    score2 = analyzer.diversification_score(multi)
    assert score2 > 8
    print("  ✅ Diversification score")


def test_rebalancer():
    """Test rebalancing suggestions."""
    holdings = [
        {"token": "ETH", "value_usd": 8000, "change_24h": 2.0},
        {"token": "SOL", "value_usd": 2000, "change_24h": -3.0},
    ]
    risks = RiskAnalyzer().analyze(holdings)
    advisor = RebalanceAdvisor("medium")
    suggestions = advisor.suggest(holdings, risks)
    assert len(suggestions) > 0
    assert all("action" in s for s in suggestions)
    print("  ✅ Rebalancer")


def test_report_generation():
    """Test report generation."""
    holdings = [
        {"token": "ETH", "amount": 2.5, "value_usd": 5000, "change_24h": 2.0},
        {"token": "SOL", "amount": 45, "value_usd": 2000, "change_24h": -3.0},
    ]
    risks = RiskAnalyzer().analyze(holdings)
    gen = ReportGenerator()
    report = gen.generate(holdings, risks)
    assert "CryptoPulse" in report
    assert "ETH" in report
    assert "Risk" in report
    print("  ✅ Report generation")


if __name__ == "__main__":
    print("🧪 Running CryptoPulse tests...\n")
    test_portfolio_creation()
    test_portfolio_holdings()
    test_risk_analyzer()
    test_diversification_score()
    test_rebalancer()
    test_report_generation()
    print("\n✅ All tests passed!")
