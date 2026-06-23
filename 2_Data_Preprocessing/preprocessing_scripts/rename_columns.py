# def rename_columns(df):

#     rename_dict = {
#         "Date": "date",
#         "Open": "open_price",
#         "High": "high_price",
#         "Low": "low_price",
#         "Close": "close_price",
#         "Volume": "volume"
#     }

#     df.rename(columns=rename_dict, inplace=True)

#     print("Columns Renamed Successfully")

#     return df
def rename_columns(df):

    df.columns = df.columns.astype(str).str.strip()

    rename_dict = {
        "Date": "date",
        "date": "date",
        "Open": "open_price",
        "open": "open_price",
        "High": "high_price",
        "high": "high_price",
        "Low": "low_price",
        "low": "low_price",
        "Close": "close_price",
        "close": "close_price",
        "Volume": "volume",
        "volume": "volume",
        "Stock Symbol": "stock_symbol",
        "stock_symbol": "stock_symbol",
        "Company Name": "company_name",
        "company_name": "company_name"
    }

    df.rename(columns=rename_dict, inplace=True)

    print("Columns Renamed Successfully")
    print("Current Columns:", list(df.columns))

    return df