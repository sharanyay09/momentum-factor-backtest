<<<<<<< HEAD
import yfinance as yf
import pandas as pd

# Expanded to 40 stocks across market caps - momentum effect shows up better
# with more dispersion than just mega-cap NIFTY 50 names.
TICKERS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
    "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "MARUTI.NS", "SUNPHARMA.NS",
    "TITAN.NS", "BAJFINANCE.NS", "WIPRO.NS", "ULTRACEMCO.NS", "NESTLEIND.NS",
    "TATAMOTORS.NS", "TATASTEEL.NS", "ADANIENT.NS", "ADANIPORTS.NS", "NTPC.NS",
    "POWERGRID.NS", "ONGC.NS", "COALINDIA.NS", "HCLTECH.NS", "TECHM.NS",
    "DRREDDY.NS", "CIPLA.NS", "DIVISLAB.NS", "GRASIM.NS", "JSWSTEEL.NS",
    "HINDALCO.NS", "BPCL.NS", "EICHERMOT.NS", "HEROMOTOCO.NS", "BAJAJ-AUTO.NS"
]

START = "2015-01-01"
END = "2025-01-01"

print(f"Downloading {len(TICKERS)} tickers from {START} to {END}...")

data = yf.download(TICKERS, start=START, end=END, auto_adjust=True)["Close"]

data = data.dropna(axis=1, how="all")  # drop tickers with no data
data = data.ffill()  # forward-fill small gaps (holidays etc.)

print(f"Shape: {data.shape}")
print(f"Date range: {data.index.min()} to {data.index.max()}")
print(f"Tickers with data: {list(data.columns)}")

data.to_csv("prices.csv")
=======
import yfinance as yf
import pandas as pd

# Expanded to 40 stocks across market caps - momentum effect shows up better
# with more dispersion than just mega-cap NIFTY 50 names.
TICKERS = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
    "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
    "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "MARUTI.NS", "SUNPHARMA.NS",
    "TITAN.NS", "BAJFINANCE.NS", "WIPRO.NS", "ULTRACEMCO.NS", "NESTLEIND.NS",
    "TATAMOTORS.NS", "TATASTEEL.NS", "ADANIENT.NS", "ADANIPORTS.NS", "NTPC.NS",
    "POWERGRID.NS", "ONGC.NS", "COALINDIA.NS", "HCLTECH.NS", "TECHM.NS",
    "DRREDDY.NS", "CIPLA.NS", "DIVISLAB.NS", "GRASIM.NS", "JSWSTEEL.NS",
    "HINDALCO.NS", "BPCL.NS", "EICHERMOT.NS", "HEROMOTOCO.NS", "BAJAJ-AUTO.NS"
]

START = "2015-01-01"
END = "2025-01-01"

print(f"Downloading {len(TICKERS)} tickers from {START} to {END}...")

data = yf.download(TICKERS, start=START, end=END, auto_adjust=True)["Close"]

data = data.dropna(axis=1, how="all")  # drop tickers with no data
data = data.ffill()  # forward-fill small gaps (holidays etc.)

print(f"Shape: {data.shape}")
print(f"Date range: {data.index.min()} to {data.index.max()}")
print(f"Tickers with data: {list(data.columns)}")

data.to_csv("prices.csv")
>>>>>>> 254a1329002667bb73547b2e01341139691cda86
print("Saved to prices.csv")