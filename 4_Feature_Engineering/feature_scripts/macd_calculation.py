def calculate_macd(df):

    ema_12 = df["close_price"].ewm(
        span=12,
        adjust=False
    ).mean()

    ema_26 = df["close_price"].ewm(
        span=26,
        adjust=False
    ).mean()

    df["MACD"] = ema_12 - ema_26

    df["signal_line"] = (
        df["MACD"].ewm(span=9, adjust=False).mean()
    )

    print("MACD Features Created")

    return df