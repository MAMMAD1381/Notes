import os
import pandas as pd
import yfinance as yf

tickers = ["AAPL", "MSFT", "AMZN", "GOOGL", "META", "TSLA", "BRK-B", "NVDA", "V", "JNJ",
           "PG", "KO", "PEP", "WMT", "MCD", "NKE", "DIS", "INTC", "IBM", "NFLX"]

os.makedirs(name='data', exist_ok=True)

dataframes = {}
for ticker in tickers:
    df = yf.download(ticker, start='2010-01-01', end='2019-12-31', interval='1d')
    dataframes[ticker] = df
    df.to_csv(f'data/{ticker}.csv')


df_open = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)
df_close = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)
df_volume = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)
df_low = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)
df_high = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)
df_adj_close = pd.DataFrame(index=dataframes['AAPL'].index, columns=tickers)

for name, df in dataframes.items():
    df_open[name] = df['Open']
    df_close[name] = df['Close']
    df_volume[name] = df['Volume']
    df_low[name] = df['Low']
    df_high[name] = df['High']
    df_adj_close[name] = df['Adj Close']

df_open.to_csv('data/open.csv')
df_close.to_csv('data/close.csv')
df_volume.to_csv('data/volume.csv')
df_low.to_csv('data/low.csv')
df_high.to_csv('data/high.csv')
df_adj_close.to_csv('data/adj_close.csv')