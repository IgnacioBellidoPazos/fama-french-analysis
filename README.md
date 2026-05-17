# Fama-French Factor Analysis

This project estimates CAPM and Fama-French 3-Factor models for a set of stocks using OLS regression in Python.

## How to run

Install dependencies:
pip install -r requirements.txt

Run the analysis:
python main.py

## Project structure
- data.py — downloads stock returns and Fama-French factors
- model.py — runs CAPM and FF3 regressions
- plot.py — generates charts
- main.py — runs the full analysis

## What you need
Download the Fama-French factors CSV from Ken French's data library and place it in the project folder:
https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html

## Results
The analysis covers AAPL, MSFT, JPM, XOM and AMZN from 2010 to 2024.
Tech stocks show negative HML betas confirming they are growth stocks.
JPM and XOM show positive HML betas confirming they are value stocks.
FF3 consistently explains more return variation than CAPM across all stocks.

