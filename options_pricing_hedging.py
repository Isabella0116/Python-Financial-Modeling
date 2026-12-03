import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def bs_call(S, K, T, r, sigma):
    if T <= 0 or sigma <= 0:
        return max(S - K, 0.0)
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)

def bs_delta(S, K, T, r, sigma):
    if T <= 0 or sigma <= 0:
        return 1.0 if S > K else 0.0
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.cdf(d1)

def implied_vol(price, S, K, T, r):
    def f(sigma):
        return bs_call(S, K, T, r, sigma) - price
    try:
        return brentq(f, 1e-4, 3.0)
    except:
        return np.nan

def garch11(returns, alpha=0.067, beta=0.882):
    returns = np.asarray(returns)
    n = len(returns)
    var = np.zeros(n)
    var[0] = np.var(returns)
    omega = np.var(returns) * (1 - alpha - beta)
    for t in range(1, n):
        var[t] = omega + alpha * returns[t-1]**2 + beta * var[t-1]
    return np.sqrt(var) * np.sqrt(252)

def mc_call(S, K, T, r, sigma, n_paths=50000, seed=42):
    np.random.seed(seed)
    z = np.random.normal(size=n_paths)
    ST1 = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * z)
    ST2 = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * (-z))
    payoff = 0.5 * (np.maximum(ST1 - K, 0) + np.maximum(ST2 - K, 0))
    return np.exp(-r * T) * np.mean(payoff)
