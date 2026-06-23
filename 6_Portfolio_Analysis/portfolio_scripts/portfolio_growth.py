def calculate_portfolio_growth(portfolio_df):

    portfolio_df["portfolio_growth"] = (
        portfolio_df["current_value"] - portfolio_df["investment_value"]
    )

    portfolio_df["portfolio_growth_percentage"] = (
        portfolio_df["portfolio_growth"] / portfolio_df["investment_value"]
    ) * 100

    print("Portfolio growth calculated successfully.")

    return portfolio_df