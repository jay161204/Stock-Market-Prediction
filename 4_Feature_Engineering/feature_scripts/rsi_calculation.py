def calculate_rsi(df, window=14):

    delta = df["close_price"].diff()

    gain = delta.where(delta > 0, 0)

    loss = -delta.where(delta < 0, 0)

    average_gain = gain.rolling(window=window).mean()

    average_loss = loss.rolling(window=window).mean()

    rs = average_gain / average_loss

    df["RSI"] = 100 - (100 / (1 + rs))

    print("RSI Feature Created")

    return df