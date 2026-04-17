import pandas as pd
import yfinance as yf

DEFAULT_TICKERS = ["NVDA", "MSFT", "PKN.WA", "BTC-USD", "GC=F", "^GSPC"]


def fetch_market_data(tickers=None, start="2022-01-01", end="2026-01-01", auto_adjust=True):
    """Download market data and return adjusted close prices."""
    tickers = tickers or DEFAULT_TICKERS
    downloaded_data = yf.download(tickers, start=start, end=end, auto_adjust=auto_adjust)
    if isinstance(downloaded_data.columns, pd.MultiIndex):
        downloaded_data = downloaded_data["Close"]
    return downloaded_data


def rename_ticker_columns(data):
    """Convert raw ticker symbols into readable asset names."""
    new_names = {
        "BTC-USD": "Bitcoin",
        "GC=F": "Gold",
        "MSFT": "Microsoft",
        "NVDA": "Nvidia",
        "PKN.WA": "Orlen",
        "^GSPC": "S&P500",
    }
    return data.rename(columns=new_names)
