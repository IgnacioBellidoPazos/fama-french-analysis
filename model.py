import pandas as pd
import statsmodels.api as sm
#Now we create the model

#Create a function to run the CAPM regression
def run_capm(data, ticker):
    # Excess return of the stock (left hand side of regression)
    y = data[ticker] - data["RF"]
    
    # Market excess return (right hand side)
    X = data[["Mkt-RF"]]
    
    # Add a constant for the intercept (alpha)
    X = sm.add_constant(X)
    
    # Run OLS regression
    model = sm.OLS(y, X).fit()
    
    return model

#Create a function to run the Fama-French 3-factor regression
def run_ff3(data, ticker):
    # Excess return of the stock
    y = data[ticker] - data["RF"]
    
    # Three factors on the right hand side
    X = data[["Mkt-RF", "SMB", "HML"]]
    
    # Add constant for alpha
    X = sm.add_constant(X)
    
    # Run OLS regression
    model = sm.OLS(y, X).fit()
    
    return model

#Create a function to summarise the results of the regression
def summarise_results(model, ticker, model_name):
    result = {
        "Ticker":      ticker,
        "Model":       model_name,
        "Alpha":       model.params["const"],
        "Alpha tstat": model.tvalues["const"],
        "Alpha pval":  model.pvalues["const"],
        "R2":          model.rsquared,
    }
    
    # Add betas for each factor
    for factor in model.params.index:
        if factor != "const":
            result[f"beta_{factor}"] = model.params[factor]
    
    return result