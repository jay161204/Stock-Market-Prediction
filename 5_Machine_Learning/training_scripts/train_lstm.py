import pandas as pd
import numpy as np
import joblib
from pathlib import Path

from sklearn.preprocessing import MinMaxScaler, LabelEncoder
from sklearn.model_selection import train_test_split

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout
from tensorflow.keras.utils import to_categorical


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

scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)
y_categorical = to_categorical(y_encoded)

sequence_length = 10

X_seq = []
y_seq = []

for i in range(sequence_length, len(X_scaled)):
    X_seq.append(X_scaled[i-sequence_length:i])
    y_seq.append(y_categorical[i])

X_seq = np.array(X_seq)
y_seq = np.array(y_seq)

X_train, X_test, y_train, y_test = train_test_split(
    X_seq,
    y_seq,
    test_size=0.2,
    shuffle=False
)

model = Sequential()

model.add(
    LSTM(
        units=64,
        return_sequences=True,
        input_shape=(X_train.shape[1], X_train.shape[2])
    )
)

model.add(Dropout(0.2))

model.add(
    LSTM(
        units=32,
        return_sequences=False
    )
)

model.add(Dropout(0.2))

model.add(Dense(32, activation="relu"))
model.add(Dense(3, activation="softmax"))

model.compile(
    optimizer="adam",
    loss="categorical_crossentropy",
    metrics=["accuracy"]
)

model.fit(
    X_train,
    y_train,
    epochs=20,
    batch_size=32,
    validation_data=(X_test, y_test)
)

loss, accuracy = model.evaluate(X_test, y_test)

print("LSTM Accuracy:", accuracy)

model.save(MODEL_DIR / "lstm_model.h5")
joblib.dump(scaler, MODEL_DIR / "scaler.pkl")
joblib.dump(label_encoder, MODEL_DIR / "lstm_label_encoder.pkl")

print("LSTM model saved successfully.")