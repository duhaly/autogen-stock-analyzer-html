import yfinance as yf
import pandas as pd
import numpy as np

def fetch_stock_data(ticker, period='6mo', interval='1d'):
    # support tickers like AAPL, 600519.SS (yfinance uses .SS for Shanghai, .SZ for Shenzhen)
    # user may pass 600519.SS or 600519.SZ - ensure format
    df = yf.download(ticker, period=period, interval=interval, progress=False, threads=False)
    if df is None or df.empty:
        return pd.DataFrame()
    df = df.rename(columns={c:c.strip() for c in df.columns})
    df.reset_index(inplace=True)
    return df

def compute_indicators(df):
    if df is None or df.empty:
        return df
    df['MA20'] = df['Close'].rolling(20).mean()
    df['MA50'] = df['Close'].rolling(50).mean()
    # MACD
    ema12 = df['Close'].ewm(span=12, adjust=False).mean()
    ema26 = df['Close'].ewm(span=26, adjust=False).mean()
    df['MACD'] = ema12 - ema26
    df['MACD_SIGNAL'] = df['MACD'].ewm(span=9, adjust=False).mean()
    # RSI
    delta = df['Close'].diff()
    up = delta.clip(lower=0)
    down = -1 * delta.clip(upper=0)
    ma_up = up.rolling(14).mean()
    ma_down = down.rolling(14).mean()
    rs = ma_up / (ma_down + 1e-9)
    df['RSI14'] = 100 - (100 / (1 + rs))
    return df

def summary_metrics(df):
    if df is None or df.empty:
        return {}
    last = df.iloc[-1]
    prev = df.iloc[-2] if len(df) > 1 else last
    ret_1d = (last['Close'] / prev['Close'] - 1) * 100
    ret_1w = (last['Close'] / df['Close'].iloc[-6] - 1) * 100 if len(df) >= 6 else None
    vol_20 = df['Close'].pct_change().rolling(20).std().iloc[-1] * (252**0.5)
    return {
        'last_close': float(last['Close']),
        'change_pct_1d': float(ret_1d),
        'change_pct_1w': float(ret_1w) if ret_1w is not None else None,
        'volatility_annual_20': float(vol_20)
    }
