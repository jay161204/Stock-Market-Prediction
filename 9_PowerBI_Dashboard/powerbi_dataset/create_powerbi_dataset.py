import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

feature_file = BASE_DIR / "4_Feature_Engineering" / "engineered_features" / "stock_features.xlsx"
prediction_file = BASE_DIR / "5_Machine_Learning" / "prediction_output" / "stock_predictions.csv"
signal_file = BASE_DIR / "5_Machine_Learning" / "prediction_output" / "buy_sell_signals.csv"
portfolio_file = BASE_DIR / "6_Portfolio_Analysis" / "portfolio_data" / "investment_report.xlsx"
sentiment_file = BASE_DIR / "7_Sentiment_Analysis" / "sentiment_output" / "sentiment_score.csv"

output_file = BASE_DIR / "9_PowerBI_Dashboard" / "powerbi_dataset" / "final_stock_dataset.xlsx"

stock_df = pd.read_excel(feature_file)
prediction_df = pd.read_csv(prediction_file)
signal_df = pd.read_csv(signal_file)
portfolio_df = pd.read_excel(portfolio_file)
sentiment_df = pd.read_csv(sentiment_file)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    stock_df.to_excel(writer, sheet_name="Stock_Data", index=False)
    prediction_df.to_excel(writer, sheet_name="Predictions", index=False)
    signal_df.to_excel(writer, sheet_name="Buy_Sell_Signals", index=False)
    portfolio_df.to_excel(writer, sheet_name="Portfolio", index=False)
    sentiment_df.to_excel(writer, sheet_name="Sentiment", index=False)

print("Power BI dataset created successfully.")
print(output_file)