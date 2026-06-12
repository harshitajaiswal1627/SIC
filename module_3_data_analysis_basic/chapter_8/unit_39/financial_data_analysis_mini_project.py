#=========FINANCIAL DATA ANALYSIS MINI PROJECT=========
#import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import yfinance as yf
import seaborn as sns
from datetime import datetime
plt.style.use('ggplot')

#STEP 1 - FUNCTION FOR DOWNLOADING DATA
def get_stock_data(ticker,start,end):
    data=yf.download(ticker,start=start,end=end,auto_adjust=False,progress=False)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    data.insert(0,"Ticker",ticker)
    return data

#STEP 2 - DOWNLOAD DATA
print("\nDownloading financial data...\n")
start_date=datetime(2020,1,1)
end_date=pd.Timestamp.today()
tickers=[
    "SPY",#S&P500
    "IYW",#Technology
    "VT",#Global Market
    "DBA",#Agriculture
    "TLT",#Bonds
    "PDBC",#Commodities
    "IAU"#Glod
]
#download all data
data_dict={}
for ticker in tickers:
    data_dict[ticker]=get_stock_data(ticker,start_date,end_date)
print("Download Complete")
print()

#STEP 3 - CREATE CLOSING PRICE DATAFRAME
print("Creating Closing Price DataFrame...")
price_list=[]
for ticker in tickers:
    temp=data_dict[ticker][["Close"]].copy()
    temp.columns=[ticker]
    price_list.append(temp)
prices=pd.concat(price_list,axis=1)
print(prices.head())
print()

#STEP 4 - VISUALISE ALL CLOSING PRICES
print("Generating Price Chart...")
plt.figure(figsize=(14,7))
for ticker in tickers:
    plt.plot(prices.index,prices[ticker],label=ticker)
plt.title("Financial Asset Prices")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.show()

#STEP 5 - COVID PERIOD ANALYSIS
print("Covid Period Analysis...")
covid=prices.loc["2020-01-01":"2020-12-31"]
plt.figure(figsize=(14,7))
for ticker in tickers:
    plt.plot(covid.index,
             covid[ticker],
             label=ticker)

plt.title("COVID Period Asset Movement")
plt.legend()

plt.show()

#STEP 6 - SPY vs GOLD vs BONDS
print("Comparing Stocks, Gold and Bonds...")

comparison = covid[["SPY", "IAU", "TLT"]]

comparison.plot(
    figsize=(12, 6),
    title="SPY vs Gold (IAU) vs Bonds (TLT)"
)

plt.show()

# STEP 7 - VOLUME ANALYSIS
print("Volume Analysis...")

volume_df = data_dict["PDBC"].tail(100)

plt.figure(figsize=(14, 5))

plt.bar(
    volume_df.index,
    volume_df["Volume"].values
)

plt.title("PDBC Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")

plt.show()

# STEP 8 - PRICE + VOLUME SUBPLOT
print("Price and Volume Subplot...")

df = data_dict["PDBC"]

fig = plt.figure(figsize=(15, 8))

ax1 = plt.subplot2grid(
    (5, 1),
    (0, 0),
    rowspan=3,
    colspan=1
)

ax2 = plt.subplot2grid(
    (5, 1),
    (3, 0),
    rowspan=2,
    colspan=1
)

ax1.plot(df.index, 
        np.ravel(df["Close"])
)
ax1.set_title("PDBC Closing Price")

ax2.bar(df.index,
        np.ravel(df["Volume"])
)
ax2.set_title("PDBC Trading Volume")

plt.tight_layout()

plt.show()

# STEP 9 - DAILY RETURN CALCULATION
print("Calculating Daily Returns...")

daily_return = prices.pct_change() * 100

daily_return.fillna(0, inplace=True)

print(daily_return.head())
print()


# STEP 10 - HISTOGRAM OF RETURNS
print("Generating Return Histogram...")

daily_return["SPY"].hist(
    bins=50,
    figsize=(10, 5)
)

plt.title("SPY Daily Return Distribution")
plt.xlabel("Daily Return (%)")
plt.ylabel("Frequency")

plt.show()

# STEP 11 - CUMULATIVE RETURNS
print("Calculating Cumulative Returns...")

cumulative_return = (
        1 + prices.pct_change()
).cumprod()

cumulative_return.plot(
    figsize=(14, 7),
    title="Cumulative Return"
)

plt.show()

# STEP 12 - CORRELATION ANALYSIS
print("Correlation Matrix\n")

correlation = daily_return.corr()

print(correlation)
print()

# STEP 13 - CORRELATION HEATMAP
print("Generating Heatmap...")

plt.figure(figsize=(10, 8))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()

# STEP 14 - MOVING AVERAGE
print("Calculating Moving Average...")

spy_ma30 = (
    prices["SPY"]
    .rolling(window=30)
    .mean()
)

plt.figure(figsize=(14, 7))

plt.plot(
    prices.index,
    prices["SPY"],
    label="SPY"
)

plt.plot(
    prices.index,
    spy_ma30,
    label="30 Day MA"
)

plt.title("SPY Moving Average")

plt.legend()

plt.show()

# STEP 15 - VOLATILITY ANALYSIS
print("Calculating Volatility...")

volatility = (
    prices["SPY"]
    .pct_change()
    .rolling(window=30)
    .std()
)

plt.figure(figsize=(14, 7))

plt.plot(
    volatility.index,
    volatility
)

plt.title("30-Day Rolling Volatility")
plt.xlabel("Date")
plt.ylabel("Volatility")

plt.show()

# STEP 16 - SUMMARY STATISTICS
print("\nSUMMARY STATISTICS\n")

print(prices.describe())

print("\nPROJECT COMPLETED SUCCESSFULLY")
print("\n===== PROJECT CONCLUSION =====")

print("1. SPY and VT have a very strong positive correlation.")
print("2. IYW is highly correlated with SPY because technology stocks drive a large portion of the US market.")
print("3. TLT shows weak or negative correlation with stocks, providing diversification benefits.")
print("4. IAU (Gold) has a relatively low correlation with equities and can be used as a hedge.")
print("5. Diversifying across stocks, bonds, commodities, and gold can help reduce portfolio risk.")