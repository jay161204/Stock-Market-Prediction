def calculate_profit_loss(portfolio_df):

    portfolio_df["profit_loss"] = (
        portfolio_df["current_value"] - portfolio_df["investment_value"]
    )

    print("Profit/Loss calculated successfully.")

    return portfolio_df