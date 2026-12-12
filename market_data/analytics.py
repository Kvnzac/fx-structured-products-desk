import numpy as np

def compute_fx_analytics(data):

    df = data.copy()

    # Daily arithmetic returns
    df["Daily_Return"] = df["Close"].pct_change()

    # Daily logarithmic returns
    df["Log_Return"] = np.log(
        df["Close"] / df["Close"].shift(1)
    )

    # 30-day annualized historical volatility
    df["Historical_Vol"] = (
        df["Log_Return"]
        .rolling(window=30)
        .std()
        * np.sqrt(252)
    )

    return df