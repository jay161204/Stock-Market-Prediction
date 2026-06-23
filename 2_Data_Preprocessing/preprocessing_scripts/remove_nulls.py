import pandas as pd


def remove_missing_values(df):

    print("Before Removing Null Values:")
    print(df.isnull().sum())

    df = df.dropna()

    print("\nAfter Removing Null Values:")
    print(df.isnull().sum())

    return df