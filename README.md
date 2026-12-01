# Python-Financial-Modeling
Quantitative Analysis of the CSI 300: Rolling Volatility, GARCH Model, Efficient Frontier, and Monte Carlo Simulation
# Python Financial Modeling

This repository contains a collection of empirical financial modeling projects implemented in Python, covering fixed income, portfolio optimization, asset pricing, and derivatives hedging.

## Project Overview

The projects demonstrate practical applications of quantitative methods in finance, including:

1. **Zero-Coupon Yield Curve Construction**  
   Bootstrapping the Chinese Treasury zero-coupon yield curve using the coupon-stripping method (continuous compounding, Act/365 day count convention).

2. **Mean-Variance Portfolio Optimization**  
   Construction of the optimal tangency portfolio under the Markowitz framework using Dow Jones Industrial Average constituents, with out-of-sample performance evaluation against the benchmark index.

3. **Capital Asset Pricing Model (CAPM)**  
   Estimation and testing of CAPM for selected U.S. equities (GE, BA, WMT, AMZN) using the S&P 500 as the market proxy.

4. **Stock Index Futures Hedging**  
   Calculation of optimal hedge ratios and evaluation of hedging effectiveness using stock index futures.

## Key Methods & Techniques

- Bootstrap method for zero rates
- Mean-variance optimization with Sharpe ratio maximization (SciPy SLSQP)
- Ordinary Least Squares (OLS) regression for CAPM
- Rolling window volatility and correlation analysis
- Monte Carlo simulation (Geometric Brownian Motion)
- Performance metrics: Sharpe ratio, maximum drawdown, tracking error

## Main Results (Selected)

**Yield Curve (2019-05-31)**  
- 0.5Y: 2.4617%  
- 1Y: 2.6397%  
- 3Y: 2.9034%  
- Upward-sloping term structure with approximately 44 bp term premium

**Optimal Portfolio (DJIA constituents)**  
- Tangency portfolio: expected annual return 14.28%, volatility 15.85%, Sharpe ratio 0.794  
- Out-of-sample (2018–2019): portfolio cumulative return +37.28% vs. DJIA +7.05%

**CAPM Estimates**  
- Beta and alpha estimated via OLS with statistical significance testing

## Tech Stack

- Python 3
- NumPy, Pandas, SciPy
- Matplotlib / Seaborn
- arch (for GARCH models where applicable)

## Disclaimer

This repository is for educational and research purposes only. The results are based on historical data and specific model assumptions. They should not be interpreted as investment advice.

---

**Author**: Li Zhuolin  
**Institution**: Dongbei University of Finance and Economics
