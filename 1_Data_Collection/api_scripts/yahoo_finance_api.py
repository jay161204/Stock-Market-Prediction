import yfinance as yf
import pandas as pd


def download_stock_data(stock_symbol, start_date, end_date):
    """
    Download historical stock data from Yahoo Finance.

    Parameters:
        stock_symbol: Stock ticker symbol
        start_date: Start date of historical data
        end_date: End date of historical data

    Returns:
        pandas DataFrame with stock data
    """

    data = yf.download(
        stock_symbol,
        start=start_date,
        end=end_date,
        auto_adjust=False
    )

    if data.empty:
        return pd.DataFrame()
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)


    data.reset_index(inplace=True)

    data.rename(columns={
        "Date": "date",
        "Open": "open_price",
        "High": "high_price",
        "Low": "low_price",
        "Close": "close_price",
        "Adj Close": "adj_close",
        "Volume": "volume"
    }, inplace=True)

    return data