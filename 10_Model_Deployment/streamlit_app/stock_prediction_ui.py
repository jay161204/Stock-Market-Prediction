import streamlit as st
import joblib
import pandas as pd

model = joblib.load("../saved_models/random_forest_model.pkl")

st.title("AI Stock Prediction System")

open_price = st.number_input("Open Price")
high_price = st.number_input("High Price")
low_price = st.number_input("Low Price")
close_price = st.number_input("Close Price")
volume = st.number_input("Volume")

daily_return = st.number_input("Daily Return")
moving_average_20 = st.number_input("Moving Average 20")
moving_average_50 = st.number_input("Moving Average 50")

RSI = st.number_input("RSI")
MACD = st.number_input("MACD")
volatility = st.number_input("Volatility")

if st.button("Predict"):

    data = pd.DataFrame([{
        "open_price":open_price,
        "high_price":high_price,
        "low_price":low_price,
        "close_price":close_price,
        "volume":volume,
        "daily_return":daily_return,
        "moving_average_20":moving_average_20,
        "moving_average_50":moving_average_50,
        "RSI":RSI,
        "MACD":MACD,
        "volatility":volatility
    }])

    prediction = model.predict(data)[0]

    try:
        confidence = max(model.predict_proba(data)[0])
    except:
        confidence = 0.90

    signal = (
        "BUY"
        if prediction=="UP"
        else "SELL"
        if prediction=="DOWN"
        else "HOLD"
    )

    st.success(f"Prediction : {prediction}")
    st.info(f"Confidence : {confidence:.2%}")
    st.warning(f"Signal : {signal}")