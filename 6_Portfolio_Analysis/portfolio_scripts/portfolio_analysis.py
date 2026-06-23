import pandas as pd
from pathlib import Path

from portfolio_return import calculate_portfolio_value
from profit_loss import calculate_profit_loss
from risk_analysis import calculate_risk_score
from portfolio_growth import calculate_portfolio_growth


# ==========================================
# PATH SETUP
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR
    / "4_Feature_Engineering"
    / "engineered_features"
    / "stock_features.xlsx"
)

OUTPUT_DIR = (
    BASE_DIR
    / "6_Portfolio_Analysis"
    / "portfolio_data"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CSV_OUTPUT = OUTPUT_DIR / "investor_portfolio.csv"
EXCEL_OUTPUT = OUTPUT_DIR / "investment_report.xlsx"


# ==========================================
# LOAD STOCK FEATURE DATA
# ==========================================

print("Loading stock feature data...")

stock_df = pd.read_excel(INPUT_FILE)

stock_df["date"] = pd.to_datetime(stock_df["date"])

stock_df = stock_df.sort_values(["stock_symbol", "date"])

print("Stock feature data loaded successfully.")


# ==========================================
# CREATE SAMPLE INVESTOR PORTFOLIO
# ==========================================

portfolio_df = pd.DataFrame({
    "investor_id": [101, 101, 101, 101, 101],
    "stock_symbol": [
        "RELIANCE.NS",
        "TCS.NS",
        "INFY.NS",
        "HDFCBANK.NS",
        "ICICIBANK.NS"
    ],
    "quantity": [10, 5, 8, 12, 15],
    "buy_price": [2500, 3500, 1400, 1550, 1050],
    "buy_date": [
        "2024-01-10",
        "2024-02-15",
        "2024-03-20",
        "2024-04-05",
        "2024-05-12"
    ]
})

portfolio_df["buy_date"] = pd.to_datetime(portfolio_df["buy_date"])


# ==========================================
# GET LATEST PRICE AND VOLATILITY
# ==========================================

latest_stock_data = (
    stock_df
    .sort_values(["stock_symbol", "date"])
    .groupby("stock_symbol")
    .tail(1)
)

latest_stock_data = latest_stock_data[
    [
        "stock_symbol",
        "close_price",
        "volatility"
    ]
]

latest_stock_data.rename(
    columns={"close_price": "current_price"},
    inplace=True
)


# ==========================================
# MERGE PORTFOLIO WITH LATEST PRICE
# ==========================================

portfolio_df = portfolio_df.merge(
    latest_stock_data,
    on="stock_symbol",
    how="left"
)


# ==========================================
# CALCULATE PORTFOLIO METRICS
# ==========================================

portfolio_df = calculate_portfolio_value(portfolio_df)

portfolio_df = calculate_profit_loss(portfolio_df)

portfolio_df = calculate_risk_score(portfolio_df)

portfolio_df = calculate_portfolio_growth(portfolio_df)


# ==========================================
# FINAL REQUIRED COLUMNS
# ==========================================

final_columns = [
    "investor_id",
    "stock_symbol",
    "quantity",
    "buy_price",
    "buy_date",
    "current_price",
    "investment_value",
    "current_value",
    "profit_loss",
    "return_percentage",
    "risk_score"
]

portfolio_df = portfolio_df[final_columns]


# ==========================================
# SAVE OUTPUT FILES
# ==========================================

portfolio_df.to_csv(CSV_OUTPUT, index=False)
portfolio_df.to_excel(EXCEL_OUTPUT, index=False)

print("\nPortfolio Analysis Completed Successfully")
print("CSV saved at:", CSV_OUTPUT)
print("Excel saved at:", EXCEL_OUTPUT)