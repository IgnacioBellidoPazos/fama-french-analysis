import pandas as pd
from data import get_stock_returns, get_ff3_factors
from model import run_capm, run_ff3, summarise_results

# Configuration
TICKERS = ["AAPL", "MSFT", "JPM", "XOM", "AMZN"]
START = "2010-01-01"
END = "2024-12-31"

# Download data
print("Downloading stock returns...")
returns = get_stock_returns(TICKERS, START, END)

print("Loading Fama-French factors...")
factors = get_ff3_factors(START, END)

# Merge into one DataFrame
data = returns.join(factors, how="inner")


# Run regressions for each ticker
results = []

for ticker in TICKERS:
    capm = run_capm(data, ticker)
    ff3 = run_ff3(data, ticker)
    
    results.append(summarise_results(capm, ticker, "CAPM"))
    results.append(summarise_results(ff3, ticker, "FF3"))

# Convert to DataFrame and print
summary = pd.DataFrame(results)
print(summary)

# Plot the factor loadings
from plot import plot_factor_loadings
plot_factor_loadings(summary)


# Plot the alpha comparison
from plot import plot_factor_loadings, plot_alpha_comparison
plot_alpha_comparison(summary)
