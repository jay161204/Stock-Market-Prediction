import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

REPORT_DIR = BASE_DIR / "8_Excel_Reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

FEATURE_FILE = BASE_DIR / "4_Feature_Engineering" / "engineered_features" / "stock_features.xlsx"
PORTFOLIO_FILE = BASE_DIR / "6_Portfolio_Analysis" / "portfolio_data" / "investment_report.xlsx"
PREDICTION_FILE = BASE_DIR / "5_Machine_Learning" / "prediction_output" / "stock_predictions.csv"
SIGNAL_FILE = BASE_DIR / "5_Machine_Learning" / "prediction_output" / "buy_sell_signals.csv"

# Load data
stock_df = pd.read_excel(FEATURE_FILE)
portfolio_df = pd.read_excel(PORTFOLIO_FILE)
prediction_df = pd.read_csv(PREDICTION_FILE)
signal_df = pd.read_csv(SIGNAL_FILE)

# 1. Stock Analysis Report
stock_report = stock_df[
    [
        "date",
        "stock_symbol",
        "company_name",
        "open_price",
        "high_price",
        "low_price",
        "close_price",
        "volume",
        "daily_return",
        "return_percentage",
    ]
]

stock_report.to_excel(
    REPORT_DIR / "stock_analysis_report.xlsx",
    index=False
)

# 2. Portfolio Report
portfolio_df.to_excel(
    REPORT_DIR / "portfolio_report.xlsx",
    index=False
)

# 3. Prediction Report
prediction_df.to_excel(
    REPORT_DIR / "prediction_report.xlsx",
    index=False
)

# 4. Technical Indicator Report
technical_report = stock_df[
    [
        "date",
        "stock_symbol",
        "company_name",
        "close_price",
        "moving_average_20",
        "moving_average_50",
        "RSI",
        "MACD",
        "signal_line",
        "bollinger_upper",
        "bollinger_lower",
        "volatility",
    ]
]

technical_report.to_excel(
    REPORT_DIR / "technical_indicator_report.xlsx",
    index=False
)

# 5. Buy/Sell Signal Report
signal_df.to_excel(
    REPORT_DIR / "buy_sell_signal_report.xlsx",
    index=False
)

print("All Excel reports created successfully.")
print("Reports saved in:", REPORT_DIR)