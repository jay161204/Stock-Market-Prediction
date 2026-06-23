# import pandas as pd


# def format_date(df):

#     df["date"] = pd.to_datetime(df["date"])

#     print("Date Column Converted Successfully")

#     return df
# import pandas as pd



import pandas as pd


def format_date(df):

    # remove spaces from columns
    df.columns = df.columns.astype(str).str.strip()

    # check which column contains date
    if "date" in df.columns:
        date_col = "date"

    elif "Date" in df.columns:
        date_col = "Date"

    elif "index" in df.columns:
        date_col = "index"

    else:
        raise KeyError(
            f"Date column not found. Available columns: {list(df.columns)}"
        )

    # convert to datetime
    df[date_col] = pd.to_datetime(df[date_col])

    # rename final date column
    df.rename(columns={date_col: "date"}, inplace=True)

    print("Date Column Converted Successfully")

    return df