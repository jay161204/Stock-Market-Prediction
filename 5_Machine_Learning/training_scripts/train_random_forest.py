import pandas as pd
import joblib
from pathlib import Path
import logging
from datetime import datetime
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report


BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR /
    "4_Feature_Engineering" /
    "engineered_features" /
    "stock_features.xlsx"
)

MODEL_DIR = BASE_DIR / "5_Machine_Learning" / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)

LOG_DIR = (
    BASE_DIR /
    "12_Logs_and_Monitoring" /
    "training_logs"
)

LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "model_training.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Random Forest Training Started")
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

model = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    random_state=42,
    class_weight="balanced"
)

# model.fit(X_train, y_train)

# pred = model.predict(X_test)
try:

    model.fit(X_train, y_train)

    pred = model.predict(X_test)

    ...

except Exception as e:

    logging.error(f"Training Error: {str(e)}")
    raise
# print("Random Forest Accuracy:", accuracy_score(y_test, pred))
# print(classification_report(y_test, pred, target_names=label_encoder.classes_))
accuracy = accuracy_score(y_test, pred)

report = classification_report(
    y_test,
    pred,
    target_names=label_encoder.classes_
)

print("Random Forest Accuracy:", accuracy)
print(report)

logging.info(f"Random Forest Accuracy: {accuracy}")
logging.info("\n" + report)
metrics_file = LOG_DIR / "training_metrics.log"

with open(metrics_file, "a") as f:
    f.write(
        f"""
=========================================
Training Time : {datetime.now()}

Model : Random Forest

Accuracy : {accuracy}

Classification Report:

{report}

=========================================

"""
    )
joblib.dump(model, MODEL_DIR / "random_forest_model.pkl")
joblib.dump(label_encoder, MODEL_DIR / "label_encoder.pkl")
logging.info("Random Forest Model Saved Successfully")
logging.info("Label Encoder Saved Successfully")
print("Random Forest model saved successfully.")