import ccxt
import pandas as pd
import matplotlib.pyplot as plt

symbols = ["BTC/USDT", "BNB/USDT", "ADA/USDT", "XRP/USDT",
           "SOL/USDT", "PENGU/USDT", "AVAX/USDT"]
timeframe = "1d"   # ajusta según lo que usaste
limit = 365        # PENGU es reciente, tiene poco historial

exchange = ccxt.binance()

closes = {}
for sym in symbols:
    ohlcv = exchange.fetch_ohlcv(sym, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(ohlcv, columns=["ts", "open", "high", "low", "close", "volume"])
    df["ts"] = pd.to_datetime(df["ts"], unit="ms")
    closes[sym] = df.set_index("ts")["close"]

prices = pd.DataFrame(closes).dropna()
returns = prices.pct_change().dropna()
corr = returns.corr()

fig, ax = plt.subplots()
im = ax.imshow(corr.values)
ax.set_xticks(range(len(corr.columns)))
ax.set_yticks(range(len(corr.columns)))
ax.set_xticklabels(corr.columns, rotation=45)
ax.set_yticklabels(corr.columns)
ax.set_title("Correlation Matrix")
fig.colorbar(im)
plt.show()