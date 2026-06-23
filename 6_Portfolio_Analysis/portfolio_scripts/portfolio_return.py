def calculate_portfolio_value(portfolio_df):

    portfolio_df["investment_value"] = (
        portfolio_df["quantity"] * portfolio_df["buy_price"]
    )

    portfolio_df["current_value"] = (
        portfolio_df["quantity"] * portfolio_df["current_price"]
    )

    portfolio_df["return_percentage"] = (
        (portfolio_df["current_value"] - portfolio_df["investment_value"])
        / portfolio_df["investment_value"]
    ) * 100

    print("Portfolio return calculated successfully.")

    return portfolio_df