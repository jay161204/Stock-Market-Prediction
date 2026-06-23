import pandas as pd
from pathlib import Path

from remove_nulls import remove_missing_values
from duplicate_removal import remove_duplicates
from format_date_columns import format_date
from rename_columns import rename_columns
from sort_stock_data import sort_stock_dataframe

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "1_Data_Collection" / "collected_data.xlsx"

OUTPUT_DIR = BASE_DIR / "2_Data_Preprocessing" / "cleaned_data"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CSV_OUTPUT = OUTPUT_DIR / "cleaned_stock_data.csv"

EXCEL_OUTPUT = OUTPUT_DIR / "cleaned_stock_data.xlsx"

# ==========================================
# LOAD DATA
# ==========================================

print("Loading Dataset...")

df = pd.read_excel(INPUT_FILE)

print("Dataset Loaded Successfully")

# ==========================================
# RENAME COLUMNS
# ==========================================

df = rename_columns(df)

# ==========================================
# REMOVE NULL VALUES
# ==========================================

df = remove_missing_values(df)

# ==========================================
# REMOVE DUPLICATES
# ==========================================

df = remove_duplicates(df)

# ==========================================
# FORMAT DATE COLUMN
# ==========================================

df = format_date(df)

# ==========================================
# SORT DATA
# ==========================================

df = sort_stock_dataframe(df)

# ==========================================
# KEEP REQUIRED COLUMNS
# ==========================================

# create company_name automatically if missing
company_map = {
    "RELIANCE.NS": "Reliance Industries",
    "TCS.NS": "Tata Consultancy Services",
    "INFY.NS": "Infosys",
    "HDFCBANK.NS": "HDFC Bank",
    "ICICIBANK.NS": "ICICI Bank"
}

if "company_name" not in df.columns:
    df["company_name"] = df["stock_symbol"].map(company_map)

required_columns = [
    "date",
    "stock_symbol",
    "company_name",
    "open_price",
    "high_price",
    "low_price",
    "close_price",
    "volume"
]

df = df[required_columns]


# ==========================================
# SAVE CLEAN DATA
# ==========================================

df.to_csv(CSV_OUTPUT, index=False)

df.to_excel(EXCEL_OUTPUT, index=False)

print("\nCleaned CSV Saved:")
print(CSV_OUTPUT)

print("\nCleaned Excel Saved:")
print(EXCEL_OUTPUT)

print("\nData Preprocessing Completed Successfully")