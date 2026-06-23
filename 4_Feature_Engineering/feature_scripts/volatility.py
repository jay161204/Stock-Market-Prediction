def calculate_volatility(df):

    df["volatility"] = (
        df["daily_return"].rolling(window=20).std()
    )

    print("Volatility Feature Created")

    return df