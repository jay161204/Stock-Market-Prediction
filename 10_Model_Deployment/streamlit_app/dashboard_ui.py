import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv(
"../../4_Feature_Engineering/engineered_features/stock_features.csv"
)

st.title("Stock Analytics Dashboard")

fig = px.line(
    df,
    x="date",
    y="close_price",
    color="stock_symbol",
    title="Stock Price Trend"
)

st.plotly_chart(fig,use_container_width=True)

fig2 = px.line(
    df,
    x="date",
    y="volume",
    color="stock_symbol",
    title="Volume Trend"
)

st.plotly_chart(fig2,use_container_width=True)