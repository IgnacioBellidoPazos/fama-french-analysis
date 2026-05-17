import matplotlib.pyplot as plt
import pandas as pd
def plot_factor_loadings(summary):
    # Keep only FF3 results and the beta columns
    ff3 = summary[summary["Model"] == "FF3"]
    
    tickers = ff3["Ticker"]
    x = range(len(tickers))
    width = 0.25
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.bar([i - width for i in x], ff3["beta_Mkt-RF"], width, label="Market (β)")
    ax.bar([i for i in x], ff3["beta_SMB"], width, label="SMB (β)")
    ax.bar([i + width for i in x], ff3["beta_HML"], width, label="HML (β)")
    
    ax.set_xticks(x)
    ax.set_xticklabels(tickers)
    ax.axhline(0, color="black", linewidth=0.8, linestyle="--")
    ax.set_title("Fama-French 3-Factor Loadings by Stock")
    ax.set_ylabel("Beta")
    ax.legend()
    
    plt.tight_layout()
    plt.show()

#Alpha comparison plot
def plot_alpha_comparison(summary):
    capm = summary[summary["Model"] == "CAPM"][["Ticker", "Alpha"]].rename(columns={"Alpha": "CAPM"})
    ff3 = summary[summary["Model"] == "FF3"][["Ticker", "Alpha"]].rename(columns={"Alpha": "FF3"})
    
    df = capm.merge(ff3, on="Ticker")
    df["CAPM"] = df["CAPM"] * 12 * 100
    df["FF3"] = df["FF3"] * 12 * 100
    
    x = range(len(df))
    width = 0.35
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.bar([i - width/2 for i in x], df["CAPM"], width, label="CAPM α")
    ax.bar([i + width/2 for i in x], df["FF3"], width, label="FF3 α")
    
    ax.set_xticks(x)
    ax.set_xticklabels(df["Ticker"])
    ax.axhline(0, color="black", linewidth=0.8, linestyle="--")
    ax.set_title("Annualised Alpha: CAPM vs FF3")
    ax.set_ylabel("Alpha (%)")
    ax.legend()
    
    plt.tight_layout()
    plt.show()


    