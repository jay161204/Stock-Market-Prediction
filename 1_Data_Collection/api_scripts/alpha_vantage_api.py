"""
This file is optional.

You can use this file later if you want to collect stock data
from Alpha Vantage API instead of Yahoo Finance.

For now, this project uses Yahoo Finance through yfinance.
"""


def alpha_vantage_info():
    message = """
    Alpha Vantage API Integration

    Steps:
    1. Create free API key from Alpha Vantage.
    2. Store API key safely in .env file.
    3. Use requests library to call Alpha Vantage endpoint.
    4. Convert response into pandas DataFrame.
    5. Save data into CSV or Excel.

    This file is kept for future extension.
    """
    return message


if __name__ == "__main__":
    print(alpha_vantage_info())