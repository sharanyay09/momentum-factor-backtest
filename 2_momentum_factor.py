<<<<<<< HEAD
import pandas as pd
import numpy as np

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)

# Resample to month-end prices
monthly = prices.resample("ME").last()

# 12-month momentum, skipping most recent month (standard academic construction:
# avoids short-term reversal effect contaminating the momentum signal)
LOOKBACK = 12
SKIP = 1

momentum = monthly.pct_change(LOOKBACK).shift(SKIP)

# Drop rows where we don't have enough history yet
momentum = momentum.dropna(how="all")

print(f"Momentum matrix shape: {momentum.shape}")
print(f"Date range: {momentum.index.min()} to {momentum.index.max()}")

# Rank stocks into quintiles each month (1 = lowest momentum, 5 = highest)
def rank_quintile(row):
    valid = row.dropna()
    if len(valid) < 5:
        return pd.Series(index=row.index, dtype=float)
    return pd.qcut(valid, 5, labels=False, duplicates="drop") + 1

quintiles = momentum.apply(rank_quintile, axis=1)

print("\nSample quintile assignments (last month):")
print(quintiles.iloc[-1].dropna().sort_values())

momentum.to_csv("momentum_scores.csv")
quintiles.to_csv("quintiles.csv")
=======
import pandas as pd
import numpy as np

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)

# Resample to month-end prices
monthly = prices.resample("ME").last()

# 12-month momentum, skipping most recent month (standard academic construction:
# avoids short-term reversal effect contaminating the momentum signal)
LOOKBACK = 12
SKIP = 1

momentum = monthly.pct_change(LOOKBACK).shift(SKIP)

# Drop rows where we don't have enough history yet
momentum = momentum.dropna(how="all")

print(f"Momentum matrix shape: {momentum.shape}")
print(f"Date range: {momentum.index.min()} to {momentum.index.max()}")

# Rank stocks into quintiles each month (1 = lowest momentum, 5 = highest)
def rank_quintile(row):
    valid = row.dropna()
    if len(valid) < 5:
        return pd.Series(index=row.index, dtype=float)
    return pd.qcut(valid, 5, labels=False, duplicates="drop") + 1

quintiles = momentum.apply(rank_quintile, axis=1)

print("\nSample quintile assignments (last month):")
print(quintiles.iloc[-1].dropna().sort_values())

momentum.to_csv("momentum_scores.csv")
quintiles.to_csv("quintiles.csv")
>>>>>>> 254a1329002667bb73547b2e01341139691cda86
print("\nSaved momentum_scores.csv and quintiles.csv")