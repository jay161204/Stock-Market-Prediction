def remove_duplicates(df):

    before_rows = len(df)

    df = df.drop_duplicates()

    after_rows = len(df)

    print(f"Duplicate Rows Removed: {before_rows - after_rows}")

    return df