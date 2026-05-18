"""
CryptoPulse - Output formatting utilities
"""


def format_usd(value):
    """Format USD value with commas."""
    return f"${value:,.2f}"


def format_percentage(value):
    """Format percentage with sign."""
    return f"{value:+.2f}%" if value != 0 else "0.00%"


def format_token_amount(amount, decimals=4):
    """Format token amount."""
    if amount >= 1_000_000:
        return f"{amount/1_000_000:.2f}M"
    elif amount >= 1_000:
        return f"{amount/1_000:.2f}K"
    else:
        return f"{amount:.{decimals}f}"


def risk_bar(score, width=10):
    """Create a visual risk bar."""
    filled = int(score * width / 10)
    empty = width - filled
    if score < 3:
        char = "🟩"
    elif score < 7:
        char = "🟨"
    else:
        char = "🟥"
    return char * filled + "⬜" * empty


def truncate_address(addr, chars=6):
    """Truncate a blockchain address."""
    if len(addr) <= chars * 2 + 3:
        return addr
    return f"{addr[:chars]}...{addr[-chars:]}"

