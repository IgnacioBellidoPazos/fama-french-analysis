#==================================================================
#Fama French 3-Factor Model 
# Author: Ignacio Bellido 
#=================================================================
# data.py
# Downloads stock prices and Fama-French factors

from urllib import response

import pandas as pd
import yfinance as yf
import statsmodels.api as sm
import io
import zipfile
import requests

#Create a function to download stock prices
def get_stock_returns(tickers, start, end):
    #Download stock data
    raw = yf.download(tickers, start=start, end=end, auto_adjust=True, progress=False)
    prices = raw["Close"]
    monthly = prices.resample("ME").last()
    returns = monthly.pct_change().dropna()
    return returns
    
#Create a function to download Fama-French factors  
def get_ff3_factors(start, end):
    # Read the CSV file directly
    ff3 = pd.read_csv("F-F_Research_Data_Factors.csv", skiprows=3, index_col=0)
    
    # Keep only monthly rows (they have 6 digit dates like 202001)
    ff3.index = ff3.index.astype(str).str.strip()
    ff3 = ff3[ff3.index.str.len() == 6]
    
    # Convert index to datetime and filter by date range
    ff3.index = pd.to_datetime(ff3.index, format="%Y%m") + pd.offsets.MonthEnd(0)
    ff3 = ff3[(ff3.index >= start) & (ff3.index <= end)]
    
    # Convert from percentage to decimal
    ff3 = ff3.astype(float) / 100
    
    return ff3

