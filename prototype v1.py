# Dashboard overview of the market with:
#       EQT, FX (USD), Commo (gold: GC=F, crude oil = WTI or USO, wheat: ZW=F), bonds 10Y = ^TNX($TLT) (inflation-linked bonds)
#       Growth, inflation, volatility, and yield      

# Dashboard updated on a daily basis
# Data goes back as far as possible, with widget slider to choose time frame

# import streamlit as st
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt


### Getting the data downloaded from Yahoo Finance ###
def get_data(ticker, filename):
    data = yf.download(ticker) ["Close"]
    data.to_csv(filename)
    
ticker_filename = {
    "SPY": "spy_data.csv",
    "DX-Y.NYB": "usd_data.csv",
    "GC=F": "gold_data.csv",
    "WTI": "crudeoil_data.csv",
    "ZW=F": "wheat_data.csv",
    "^TNX": "bonds10Y_data.csv"
}


for ticker, filename in ticker_filename.items():
    get_data(ticker, filename)


### Sanity check ###

# Check missing values
def check_na_values(data):
    null_sum = data.isna().sum()
    null_percentage = null_sum/len(data)
    print(f"Percentage of missing values:\n{null_percentage} Count of missing values:\n{null_sum}")


#SPY
spy = (pd.read_csv("spy_data.csv", index_col=0, parse_dates=True)["SPY"].pct_change() + 1).cumprod()

check_na_values(spy)
#data = yf.download("SPY", start= "1993-01-01")["Close"]
"""#data.to_csv("spy_data.csv")"""

#

### Check for misisng values
#missing_value = data[data["SPY"].isna() == True]
#missing_value = data.isna()

# Plot data
#spy.plot(label="SPY")
#plt.ylabel("SPY Closing Price")
#plt.title("SPY Closing price over time")
#plt.yscale("log")

# df.fillna(method='ffill', inplace=True) # forward fill to impute missing values

# FX using USD index 
#usd = (yf.download("DX-Y.NYB", start= "1993-01-01")['Close'].pct_change() +1).cumprod()
#usd['DX-Y.NYB'].plot() #label= "USD Index")
#usd.to_csv("usd_data.csv")

#usdeur = (yf.download("EURUSD=X", start= "1993-01-01")['Close'].pct_change() +1).cumprod()
#usdeur['EURUSD=X'].plot(color="green")#label= "EUR/USD", color="green")
#usdeur.to_csv("usdeur_data.csv")

#plt.legend()
#plt.show()

#print(usd)
#print(data.index)

