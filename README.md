# momentum-factor-backtest# Momentum Factor Backtesting Engine (NSE)

A long-only 12-month price momentum backtest on 40 NSE-listed stocks, built in Python (pandas) with monthly rebalancing and transaction cost modeling.

**Period:** 2015–2025 | **Universe:** 40 NSE stocks | **Benchmark:** equal-weight portfolio of the same universe



## Results

| Metric | Momentum | Equal-weight benchmark |

| CAGR | 25.2% | 23.4% |
| Sharpe ratio | 1.29 | 1.39 |
| Max drawdown | [X%] | [X%] |
| Annualized volatility | [X%] | [X%] |
| Avg. monthly turnover | [X%] | n/a |



**Takeaway:** momentum earned a higher CAGR but a lower Sharpe than equal-weight, meaning the extra return came with more than proportional risk. [Add 1-2 lines on why, e.g. drawdown periods, volatility, turnover costs.]

---

## Methodology

1. **Universe:** 40 NSE-listed stocks [state how you chose them].
2. **Signal:** trailing 12-month price return [state whether you skip the most recent month].
3. **Portfolio construction:** long-only; each month, hold the top [N / top X%] stocks by signal, [equal-weighted].
4. **Rebalancing:** monthly, at [month-end close / next open].
5. **Transaction costs:** [X bps] per trade, applied on turnover at each rebalance.
6. **Benchmark:** equal-weight portfolio of all 40 stocks, rebalanced monthly.
7. **Data source:** [yfinance / NSE bhavcopy / other], adjusted for splits and dividends: [yes/no].

---

## Limitations



- **Survivorship bias:** the universe is [stocks listed today], so delisted or failed companies are missing, which likely flatters results.
- **Small universe:** 40 stocks limits diversification and statistical power.
- **Single period:** 2015–2025 includes [bull run / COVID crash], so results may not generalize.
- **No market impact or liquidity modeling:** costs are a flat per-trade assumption.
- **No out-of-sample test:** parameters (12-month lookback) were not tuned, but results are in-sample.

---

## Setup and usage

```bash
git clone https://github.com/Anyaverse/[repo-name].git
cd [repo-name]
pip install -r requirements.txt
python [main_file].py
```

Requirements: Python 3.[X]+, pandas, numpy, matplotlib [edit to match requirements.txt].

---

## Repo structure

```
[repo-name]/
├── [main_file].py        # backtest engine
├── data/                 # price data (or download script)
├── results/              # charts and output tables
├── requirements.txt
└── README.md
```



---

## Possible extensions

- Add a second factor (low volatility or value) and test a combined signal
- Expand and de-bias the universe (index constituents over time)
- Walk-forward / out-of-sample validation
- Sensitivity to lookback window and transaction cost assumptions

---

