import pandas as pd
import vectorbt as vbt


def load_data(csv_file, time_column):
    df = pd.read_csv(csv_file)
    df = df.set_index(time_column)
    df.index = pd.to_datetime(df.index)
    return df


def generate_signals(df, sma_short, sma_long):
    short_sma = df["Close"].rolling(window=sma_short).mean()
    long_sma = df["Close"].rolling(window=sma_long).mean()
    
    entries = (short_sma > long_sma) & (short_sma.shift(1) <= long_sma.shift(1))
    exits = (short_sma < long_sma) & (short_sma.shift(1) >= long_sma.shift(1))
    
    return entries, exits



def backtest(df, entries, exits, portfolio_config, trading_params):
    pf = vbt.Portfolio.from_signals(
        open=df['Open'],
        high=df['High'],
        low=df['Low'],
        close=df['Close'],
        entries=entries,
        exits=exits,
        size=portfolio_config['size'],
        size_type=portfolio_config['size_type'],
        fees=trading_params['fees'],
        slippage=trading_params['slippage'],
        init_cash=trading_params['init_cash'],
        freq=trading_params['freq']
    )
    return pf
