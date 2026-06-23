import pandas as pd
from pathlib import Path
from yahoo_finance_api import download_stock_data

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "raw_stock_data"
EXCEL_OUTPUT = BASE_DIR / "collected_data.xlsx"

RAW_DIR.mkdir(parents=True, exist_ok=True)

STOCKS = {
    "RELIANCE.NS": "reliance_raw.csv",
    "TCS.NS": "tcs_raw.csv",
    "INFY.NS": "infy_raw.csv",
    "HDFCBANK.NS": "hdfcbank_raw.csv",
    "ICICIBANK.NS": "icicibank_raw.csv"
}

START_DATE = "2020-01-01"
END_DATE = "2026-01-01"

all_stock_data = []

for stock_symbol, file_name in STOCKS.items():
    print(f"Downloading data for {stock_symbol}...")

    df = download_stock_data(
        stock_symbol=stock_symbol,
        start_date=START_DATE,
        end_date=END_DATE
    )

    if df.empty:
        print(f"No data found for {stock_symbol}")
        continue

    df["stock_symbol"] = stock_symbol

    csv_path = RAW_DIR / file_name
    df.to_csv(csv_path, index=False)

    print(f"Saved file: {csv_path}")

    all_stock_data.append(df)

if all_stock_data:
    combined_df = pd.concat(all_stock_data, ignore_index=True)

    # Extra safety: remove MultiIndex columns before Excel export
    if isinstance(combined_df.columns, pd.MultiIndex):
        combined_df.columns = combined_df.columns.get_level_values(0)

    combined_df.to_excel(EXCEL_OUTPUT, index=False)

    print("Combined Excel file created successfully.")
    print(f"Output file: {EXCEL_OUTPUT}")
else:
    print("No data downloaded.")