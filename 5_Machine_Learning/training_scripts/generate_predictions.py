import pandas as pd
import joblib
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR /
    "4_Feature_Engineering" /
    "engineered_features" /
    "stock_features.xlsx"
)

MODEL_DIR = BASE_DIR / "5_Machine_Learning" / "models"

OUTPUT_DIR = (
    BASE_DIR /
    "5_Machine_Learning" /
    "prediction_output"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PREDICTION_OUTPUT = OUTPUT_DIR / "stock_predictions.csv"
SIGNAL_OUTPUT = OUTPUT_DIR / "buy_sell_signals.csv"


df = pd.read_excel(INPUT_FILE)

features = [
    "open_price",
    "high_price",
    "low_price",
    "close_price",
    "volume",
    "daily_return",
    "moving_average_20",
    "moving_average_50",
    "RSI",
    "MACD",
    "volatility"
]

model = joblib.load(MODEL_DIR / "xgboost_model.pkl")
label_encoder = joblib.load(MODEL_DIR / "label_encoder.pkl")

X = df[features]

pred = model.predict(X)

df["predicted_trend"] = label_encoder.inverse_transform(pred)
df["confidence_score"] = model.predict_proba(X).max(axis=1) * 100
df["confidence_score"] = df["confidence_score"].round(2)


def create_signal(row):
    if (
        row["predicted_trend"] == "UP"
        and row["RSI"] < 70
        and row["MACD"] > row["signal_line"]
    ):
        return "BUY"

    elif (
        row["predicted_trend"] == "DOWN"
        and row["RSI"] > 30
        and row["MACD"] < row["signal_line"]
    ):
        return "SELL"

    else:
        return "HOLD"


df["signal"] = df.apply(create_signal, axis=1)

prediction_columns = [
    "date",
    "stock_symbol",
    "company_name",
    "close_price",
    "predicted_trend",
    "confidence_score",
    "signal"
]

df[prediction_columns].to_csv(PREDICTION_OUTPUT, index=False)

signal_columns = [
    "date",
    "stock_symbol",
    "close_price",
    "RSI",
    "MACD",
    "signal_line",
    "predicted_trend",
    "signal",
    "confidence_score"
]

df[signal_columns].to_csv(SIGNAL_OUTPUT, index=False)

print("Prediction file saved successfully.")
print("Buy/Sell signal file saved successfully.")