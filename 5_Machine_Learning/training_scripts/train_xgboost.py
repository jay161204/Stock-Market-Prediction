import pandas as pd
import joblib
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report
from xgboost import XGBClassifier


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR /
    "4_Feature_Engineering" /
    "engineered_features" /
    "stock_features.xlsx"
)

MODEL_DIR = BASE_DIR / "5_Machine_Learning" / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


df = pd.read_excel(INPUT_FILE)

df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["stock_symbol", "date"])

df["next_close"] = df.groupby("stock_symbol")["close_price"].shift(-1)

df["price_movement"] = (
    (df["next_close"] - df["close_price"]) / df["close_price"]
) * 100


def create_trend(value):
    if value > 0.3:
        return "UP"
    elif value < -0.3:
        return "DOWN"
    else:
        return "STABLE"


df["trend"] = df["price_movement"].apply(create_trend)

df.dropna(inplace=True)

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

X = df[features]
y = df["trend"]

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    shuffle=False
)

model = XGBClassifier(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    eval_metric="mlogloss",
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print("XGBoost Accuracy:", accuracy_score(y_test, pred))
print(classification_report(y_test, pred, target_names=label_encoder.classes_))

joblib.dump(model, MODEL_DIR / "xgboost_model.pkl")
joblib.dump(label_encoder, MODEL_DIR / "label_encoder.pkl")

print("XGBoost model saved successfully.")