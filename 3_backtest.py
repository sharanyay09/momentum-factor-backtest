<<<<<<< HEAD
import pandas as pd
import numpy as np

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
quintiles = pd.read_csv("quintiles.csv", index_col=0, parse_dates=True)

monthly_prices = prices.resample("ME").last()
monthly_returns = monthly_prices.pct_change()

# Transaction cost per trade (one-way), in decimal. 10 bps = 0.001
TC = 0.001

portfolio_returns = []
prev_holdings = set()
dates = []

# We invest based on quintile signal known at END of month t,
# realize the return over month t+1 (avoids lookahead bias)
signal_dates = quintiles.index[:-1]

for i, date in enumerate(signal_dates):
    q_row = quintiles.loc[date].dropna()
    top_quintile = q_row[q_row == 5].index.tolist()

    if len(top_quintile) == 0:
        continue

    next_date = quintiles.index[i + 1]
    if next_date not in monthly_returns.index:
        continue

    rets = monthly_returns.loc[next_date, top_quintile].dropna()
    if len(rets) == 0:
        continue

    gross_return = rets.mean()  # equal-weighted

    # Transaction cost: charged on stocks that changed (turnover)
    current_holdings = set(rets.index)
    turnover = len(current_holdings.symmetric_difference(prev_holdings)) / max(len(current_holdings), 1)
    cost = turnover * TC

    net_return = gross_return - cost

    portfolio_returns.append(net_return)
    dates.append(next_date)
    prev_holdings = current_holdings

portfolio = pd.Series(portfolio_returns, index=dates, name="strategy")

# Benchmark: equal-weighted average of all stocks, same period
benchmark = monthly_returns.loc[portfolio.index].mean(axis=1)
benchmark.name = "benchmark"

# --- Performance metrics ---
def annualize_return(monthly_rets):
    cum = (1 + monthly_rets).prod()
    n_years = len(monthly_rets) / 12
    return cum ** (1 / n_years) - 1

def sharpe_ratio(monthly_rets, rf=0.0):
    excess = monthly_rets - rf / 12
    return (excess.mean() / excess.std()) * np.sqrt(12)

def max_drawdown(monthly_rets):
    cum = (1 + monthly_rets).cumprod()
    peak = cum.cummax()
    dd = (cum - peak) / peak
    return dd.min()

print("=== STRATEGY (Top momentum quintile, long-only) ===")
print(f"CAGR: {annualize_return(portfolio):.2%}")
print(f"Sharpe Ratio: {sharpe_ratio(portfolio):.2f}")
print(f"Max Drawdown: {max_drawdown(portfolio):.2%}")
print(f"Win Rate: {(portfolio > 0).mean():.2%}")

print("\n=== BENCHMARK (Equal-weight all stocks) ===")
print(f"CAGR: {annualize_return(benchmark):.2%}")
print(f"Sharpe Ratio: {sharpe_ratio(benchmark):.2f}")
print(f"Max Drawdown: {max_drawdown(benchmark):.2%}")

results = pd.DataFrame({"strategy": portfolio, "benchmark": benchmark})
results["strategy_cum"] = (1 + results["strategy"]).cumprod()
results["benchmark_cum"] = (1 + results["benchmark"]).cumprod()
results.to_csv("backtest_results.csv")
=======
import pandas as pd
import numpy as np

prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True)
quintiles = pd.read_csv("quintiles.csv", index_col=0, parse_dates=True)

monthly_prices = prices.resample("ME").last()
monthly_returns = monthly_prices.pct_change()

# Transaction cost per trade (one-way), in decimal. 10 bps = 0.001
TC = 0.001

portfolio_returns = []
prev_holdings = set()
dates = []

# We invest based on quintile signal known at END of month t,
# realize the return over month t+1 (avoids lookahead bias)
signal_dates = quintiles.index[:-1]

for i, date in enumerate(signal_dates):
    q_row = quintiles.loc[date].dropna()
    top_quintile = q_row[q_row == 5].index.tolist()

    if len(top_quintile) == 0:
        continue

    next_date = quintiles.index[i + 1]
    if next_date not in monthly_returns.index:
        continue

    rets = monthly_returns.loc[next_date, top_quintile].dropna()
    if len(rets) == 0:
        continue

    gross_return = rets.mean()  # equal-weighted

    # Transaction cost: charged on stocks that changed (turnover)
    current_holdings = set(rets.index)
    turnover = len(current_holdings.symmetric_difference(prev_holdings)) / max(len(current_holdings), 1)
    cost = turnover * TC

    net_return = gross_return - cost

    portfolio_returns.append(net_return)
    dates.append(next_date)
    prev_holdings = current_holdings

portfolio = pd.Series(portfolio_returns, index=dates, name="strategy")

# Benchmark: equal-weighted average of all stocks, same period
benchmark = monthly_returns.loc[portfolio.index].mean(axis=1)
benchmark.name = "benchmark"

# --- Performance metrics ---
def annualize_return(monthly_rets):
    cum = (1 + monthly_rets).prod()
    n_years = len(monthly_rets) / 12
    return cum ** (1 / n_years) - 1

def sharpe_ratio(monthly_rets, rf=0.0):
    excess = monthly_rets - rf / 12
    return (excess.mean() / excess.std()) * np.sqrt(12)

def max_drawdown(monthly_rets):
    cum = (1 + monthly_rets).cumprod()
    peak = cum.cummax()
    dd = (cum - peak) / peak
    return dd.min()

print("=== STRATEGY (Top momentum quintile, long-only) ===")
print(f"CAGR: {annualize_return(portfolio):.2%}")
print(f"Sharpe Ratio: {sharpe_ratio(portfolio):.2f}")
print(f"Max Drawdown: {max_drawdown(portfolio):.2%}")
print(f"Win Rate: {(portfolio > 0).mean():.2%}")

print("\n=== BENCHMARK (Equal-weight all stocks) ===")
print(f"CAGR: {annualize_return(benchmark):.2%}")
print(f"Sharpe Ratio: {sharpe_ratio(benchmark):.2f}")
print(f"Max Drawdown: {max_drawdown(benchmark):.2%}")

results = pd.DataFrame({"strategy": portfolio, "benchmark": benchmark})
results["strategy_cum"] = (1 + results["strategy"]).cumprod()
results["benchmark_cum"] = (1 + results["benchmark"]).cumprod()
results.to_csv("backtest_results.csv")
>>>>>>> 254a1329002667bb73547b2e01341139691cda86
print("\nSaved backtest_results.csv")