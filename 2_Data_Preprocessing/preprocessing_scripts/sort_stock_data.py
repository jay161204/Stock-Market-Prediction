def sort_stock_dataframe(df):

    df = df.sort_values(
        by=["stock_symbol", "date"]
    )

    print("Data Sorted Successfully")

    return df