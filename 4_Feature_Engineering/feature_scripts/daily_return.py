def create_daily_return(df):

    # Price Change
    df["price_change"] = (
        df["close_price"] - df["open_price"]
    )

    # Daily Return
    df["daily_return"] = (
        df["close_price"].pct_change()
    )

    # Return Percentage
    df["return_percentage"] = (
        df["daily_return"] * 100
    )

    print("Daily Return Features Created")

    return df