"""
CryptoPulse - AI Crypto Portfolio Analyzer
CLI entry point
"""

import argparse
import json
import sys
from portfolio import Portfolio
from analyzer import RiskAnalyzer
from rebalancer import RebalanceAdvisor
from report import ReportGenerator


def load_config(path="config.json"):
    """Load configuration from JSON file."""
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return {"wallets": [], "risk_tolerance": "medium"}


def cmd_analyze(args):
    """Analyze a wallet or portfolio."""
    config = load_config(args.config)
    portfolio = Portfolio()

    if args.wallet:
        portfolio.add_wallet(args.wallet, args.chain)
    elif config.get("wallets"):
        for w in config["wallets"]:
            portfolio.add_wallet(w["address"], w.get("chain", "ethereum"))
    else:
        print("Error: No wallet specified. Use --wallet or add to config.json")
        sys.exit(1)

    holdings = portfolio.fetch_holdings()
    analyzer = RiskAnalyzer()
    risks = analyzer.analyze(holdings)

    print(f"\n📊 Portfolio Analysis")
    print(f"{'='*40}")
    for token, risk in risks.items():
        emoji = "🟢" if risk["score"] < 3 else "🟡" if risk["score"] < 7 else "🔴"
        print(f"  {emoji} {token}: {risk['score']}/10 - {risk['summary']}")

    total_value = sum(h.get("value_usd", 0) for h in holdings)
    print(f"\n💰 Total Value: ${total_value:,.2f}")
    print(f"📈 Tokens: {len(holdings)}")


def cmd_report(args):
    """Generate a portfolio report."""
    config = load_config(args.config)
    portfolio = Portfolio()

    for w in config.get("wallets", []):
        portfolio.add_wallet(w["address"], w.get("chain", "ethereum"))

    holdings = portfolio.fetch_holdings()
    analyzer = RiskAnalyzer()
    risks = analyzer.analyze(holdings)
    advisor = RebalanceAdvisor(config.get("risk_tolerance", "medium"))
    suggestions = advisor.suggest(holdings, risks)

    gen = ReportGenerator()
    report = gen.generate(holdings, risks, suggestions)

    if args.output:
        with open(args.output, "w") as f:
            f.write(report)
        print(f"✅ Report saved to {args.output}")
    else:
        print(report)


def cmd_rebalance(args):
    """Get rebalancing suggestions."""
    config = load_config(args.config)
    portfolio = Portfolio()

    for w in config.get("wallets", []):
        portfolio.add_wallet(w["address"], w.get("chain", "ethereum"))

    holdings = portfolio.fetch_holdings()
    analyzer = RiskAnalyzer()
    risks = analyzer.analyze(holdings)
    advisor = RebalanceAdvisor(config.get("risk_tolerance", "medium"))
    suggestions = advisor.suggest(holdings, risks)

    print(f"\n⚖️ Rebalancing Suggestions")
    print(f"{'='*40}")
    for s in suggestions:
        print(f"  → {s['action']}: {s['token']} ({s['reason']})")


def main():
    parser = argparse.ArgumentParser(
        prog="cryptopulse",
        description="AI-powered crypto portfolio analyzer"
    )
    parser.add_argument("--config", default="config.json", help="Config file path")
    sub = parser.add_subparsers(dest="command")

    # analyze
    p_analyze = sub.add_parser("analyze", help="Analyze portfolio")
    p_analyze.add_argument("--wallet", help="Wallet address")
    p_analyze.add_argument("--chain", default="ethereum", help="Blockchain")

    # report
    p_report = sub.add_parser("report", help="Generate report")
    p_report.add_argument("--output", "-o", help="Output file path")

    # rebalance
    sub.add_parser("rebalance", help="Get rebalancing suggestions")

    args = parser.parse_args()

    if args.command == "analyze":
        cmd_analyze(args)
    elif args.command == "report":
        cmd_report(args)
    elif args.command == "rebalance":
        cmd_rebalance(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

