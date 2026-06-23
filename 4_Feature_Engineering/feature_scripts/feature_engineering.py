import pandas as pd
from pathlib import Path

from daily_return import create_daily_return
from moving_average import create_moving_average
from rsi_calculation import calculate_rsi
from macd_calculation import calculate_macd
from bollinger_bands import calculate_bollinger_bands
from volatility import calculate_volatility

# ==========================================
# PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR /
    "2_Data_Preprocessing" /
    "cleaned_data" /
    "cleaned_stock_data.xlsx"
)

OUTPUT_DIR = (
    BASE_DIR /
    "4_Feature_Engineering" /
    "engineered_features"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CSV_OUTPUT = OUTPUT_DIR / "stock_features.csv"

EXCEL_OUTPUT = OUTPUT_DIR / "stock_features.xlsx"

# ==========================================
# LOAD DATA
# ==========================================

print("Loading Clean Dataset...")

df = pd.read_excel(INPUT_FILE)

print("Dataset Loaded Successfully")

print("Columns:", list(df.columns))

# ==========================================
# BASIC CLEANING
# ==========================================

df.columns = df.columns.astype(str).str.strip()

df["date"] = pd.to_datetime(df["date"])

# ==========================================
# SORT DATA
# ==========================================

df = df.sort_values(
    by=["stock_symbol", "date"]
)

# ==========================================
# FEATURE ENGINEERING
# ==========================================

# Apply features stock-wise
df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(create_daily_return)
)

df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(create_moving_average)
)

df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(calculate_rsi)
)

df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(calculate_macd)
)

df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(calculate_bollinger_bands)
)

df = (
    df.groupby("stock_symbol", group_keys=False)
    .apply(calculate_volatility)
)

# ==========================================
# REMOVE NULL VALUES
# ==========================================

df.dropna(inplace=True)

# ==========================================
# SAVE OUTPUT
# ==========================================

df.to_csv(CSV_OUTPUT, index=False)

df.to_excel(EXCEL_OUTPUT, index=False)

print("\nFeature Engineered CSV Saved:")
print(CSV_OUTPUT)

print("\nFeature Engineered Excel Saved:")
print(EXCEL_OUTPUT)

print("\nFeature Engineering Completed Successfully")