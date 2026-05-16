# CryptoPulse 🚀

AI-powered crypto portfolio analyzer that helps you understand your holdings, detect risks, and optimize your portfolio allocation.

## What it does

- **Portfolio Tracker** — Track holdings across multiple chains (Ethereum, Solana, etc.)
- **Risk Analyzer** — AI-powered risk scoring for each token
- **Rebalance Advisor** — Smart suggestions based on market conditions
- **Report Generator** — Beautiful markdown reports with insights

## Quick Start

```bash
pip install -r requirements.txt
python main.py analyze --wallet YOUR_WALLET_ADDRESS
python main.py report --output report.md
```

## Architecture

```
crypto_pulse/
├── main.py              # CLI entry point
├── portfolio.py         # Portfolio tracking & aggregation
├── analyzer.py          # AI risk analysis engine
├── rebalancer.py        # Rebalancing suggestions
├── report.py            # Report generation
├── utils/
│   ├── chains.py        # Chain configurations
│   └── formatters.py    # Output formatting
└── tests/
    └── test_portfolio.py
```

## Requirements

- Python 3.10+
- requests
- web3 (optional, for on-chain data)

## License

MIT

# v0.1

