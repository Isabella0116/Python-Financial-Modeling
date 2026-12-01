import numpy as np
import pandas as pd
from scipy.optimize import minimize
import matplotlib.pyplot as plt

def portfolio_performance(weights, mean_returns, cov_matrix):
    """Calculate portfolio return and volatility"""
    returns = np.sum(mean_returns * weights)
    std = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
    return returns, std

def negative_sharpe(weights, mean_returns, cov_matrix, risk_free_rate=0.0169):
    """Objective function: negative Sharpe ratio"""
    p_ret, p_std = portfolio_performance(weights, mean_returns, cov_matrix)
    return -(p_ret - risk_free_rate) / p_std

def optimize_portfolio(mean_returns, cov_matrix, risk_free_rate=0.0169):
    """
    Maximize Sharpe ratio under constraints:
    - weights sum to 1
    - no short selling (0 <= weight <= 1)
    """
    num_assets = len(mean_returns)
    args = (mean_returns, cov_matrix, risk_free_rate)
    constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
    bounds = tuple((0, 1) for _ in range(num_assets))
    
    # Multiple random initializations to avoid local optima
    best_result = None
    best_sharpe = -np.inf
    
    for _ in range(20):
        init_guess = np.random.dirichlet(np.ones(num_assets))
        result = minimize(negative_sharpe, init_guess, args=args,
                          method='SLSQP', bounds=bounds, constraints=constraints)
        if result.success:
            ret, std = portfolio_performance(result.x, mean_returns, cov_matrix)
            sharpe = (ret - risk_free_rate) / std
            if sharpe > best_sharpe:
                best_sharpe = sharpe
                best_result = result
    
    return best_result

# Example usage (replace with actual data)
print("Portfolio optimization module loaded successfully.")
print("Ready for mean-variance optimization with Sharpe ratio maximization.")
