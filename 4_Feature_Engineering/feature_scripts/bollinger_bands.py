def calculate_bollinger_bands(df):

    rolling_mean = (
        df["close_price"].rolling(window=20).mean()
    )

    rolling_std = (
        df["close_price"].rolling(window=20).std()
    )

    df["bollinger_upper"] = (
        rolling_mean + (rolling_std * 2)
    )

    df["bollinger_lower"] = (
        rolling_mean - (rolling_std * 2)
    )

    print("Bollinger Bands Created")

    return df