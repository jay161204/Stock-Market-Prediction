def calculate_risk_score(portfolio_df):

    def risk_category(volatility):
        if volatility >= 0.035:
            return "High Risk"
        elif volatility >= 0.02:
            return "Medium Risk"
        else:
            return "Low Risk"

    portfolio_df["risk_score"] = portfolio_df["volatility"].apply(risk_category)

    print("Risk score calculated successfully.")

    return portfolio_df