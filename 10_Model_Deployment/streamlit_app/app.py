import streamlit as st

st.set_page_config(
    page_title="AI Stock Prediction Platform",
    layout="wide"
)

page = st.sidebar.selectbox(
    "Navigation",
    [
        "Stock Prediction",
        "Analytics Dashboard"
    ]
)

if page == "Stock Prediction":
    exec(open("stock_prediction_ui.py").read())

elif page == "Analytics Dashboard":
    exec(open("dashboard_ui.py").read())