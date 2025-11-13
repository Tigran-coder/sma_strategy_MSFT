import pandas as pd
import vectorbt as vbt

df = pd.read_csv("MSFT_1hour.csv")
df = df.set_index('Time')
df.index = pd.to_datetime(df.index)
df["SMA_50"] = df["Close"].rolling(window=50).mean()
df["SMA_200"] = df["Close"].rolling(window=200).mean()

entries = (df["SMA_50"] > df["SMA_200"]) & (df["SMA_50"].shift(1) <= df["SMA_200"].shift(1))
exits   = (df["SMA_50"] < df["SMA_200"]) & (df["SMA_50"].shift(1) >= df["SMA_200"].shift(1))

pf1 = vbt.Portfolio.from_signals(
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    entries=entries,
    exits=exits,
    size=0.5,
    size_type="percent",
    fees=0.001,
    slippage=0.0002,
    init_cash=1000,
    freq="1h"
)

pf1.stats()
print(pf1.plot().show(renderer="browser"))

pf2 = vbt.Portfolio.from_signals(
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    entries=entries,
    exits=exits,
    size=10,
    size_type="amount",
    fees=0.001,
    slippage=0.0002,
    init_cash=1000,
    freq="1h"
)
pf2.stats()
print(pf2.plot().show(renderer="browser"))

pf3 = vbt.Portfolio.from_signals(
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    entries=entries,
    exits=exits,
    size=3000,
    size_type="value",
    fees=0.001,
    slippage=0.0002,
    init_cash=1000,
    freq="1h"
)
pf3.stats()
print(pf3.plot().show(renderer="browser"))

pf4 = vbt.Portfolio.from_signals(
    open=df['Open'],
    high=df['High'],
    low=df['Low'],
    close=df['Close'],
    entries=entries,
    exits=exits,
    size=0.85,
    size_type="percent",
    fees=0.001,
    slippage=0.0002,
    init_cash=1000,
    freq="1h"
)
pf4.stats()
print(pf4.plot().show(renderer="browser"))