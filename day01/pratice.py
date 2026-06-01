import pandas as pd
import numpy as np

data = {
    "channel": ["NIFTY", "BANKNIFTY", "FINNIFTY", "NIFTY"],
    "pnl":     [800,      500,      300,        -52]
}
df = pd.DataFrame(data)
def label_trade(pl):
    if pl > 500:
        return("big win")
    elif pl > 0:
        return("small win")
    else:
        return("loss")

df["postions"] = df["pnl"].apply(label_trade)
df["equity"] = df["pnl"].cumsum()
print(df)
print(df["equity"].max())
print(df["equity"].iloc[-1])