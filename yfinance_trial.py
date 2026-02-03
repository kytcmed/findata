import yfinance_trial

import yfinance as yf
import pandas as pd

# ticker = yf.ticker("0700.HK")  # Tencent - common in HK
# print(ticker.info)             # dictionary with market cap, PE, beta, sector, etc.

# Single ticker
data = yf.download("GCG25.CMX", start="2025-01-01", end="2025-12-31", progress=False)
print(data)
# # or use period shorthand
# data = yf.download("TSLA", period="1y", interval="1d")
#
# print(data.head())
#
# # Multiple tickers at once
# tickers = ["9988.HK", "0700.HK", "AAPL", "MSFT"]
# multi_data = yf.download(tickers, period="6mo", group_by="ticker")