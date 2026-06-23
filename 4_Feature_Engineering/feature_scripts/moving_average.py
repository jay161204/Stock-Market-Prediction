def create_moving_average(df):

    df["moving_average_20"] = (
        df["close_price"].rolling(window=20).mean()
    )

    df["moving_average_50"] = (
        df["close_price"].rolling(window=50).mean()
    )

    print("Moving Average Features Created")

    return df
