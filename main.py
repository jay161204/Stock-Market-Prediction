import os

def show_menu():

    print("\n" + "=" * 60)
    print("AI STOCK MARKET ANALYTICS & PREDICTION SYSTEM")
    print("=" * 60)

    print("\nSelect Module:\n")

    print("1. Data Collection")
    print("2. Data Preprocessing")
    print("3. Feature Engineering")
    print("4. Train Random Forest")
    print("5. Train XGBoost")
    print("6. Train LSTM")
    print("7. Portfolio Analysis")
    print("8. Sentiment Analysis")
    print("9. Launch Flask API")
    print("10. Launch Streamlit App")
    print("11. Open Power BI Dashboard")
    print("12. Exit")


while True:

    show_menu()

    choice = input("\nEnter Choice: ")

    try:

        if choice == "1":

            os.system(
                "python 1_Data_Collection/api_scripts/fetch_stock_data.py"
            )

        elif choice == "2":

            os.system(
                "python 2_Data_Preprocessing/preprocessing_scripts/data_cleaning.py"
            )

        elif choice == "3":

            os.system(
                "python 4_Feature_Engineering/feature_scripts/daily_return.py"
            )

            os.system(
                "python 4_Feature_Engineering/feature_scripts/moving_average.py"
            )

            os.system(
                "python 4_Feature_Engineering/feature_scripts/rsi_calculation.py"
            )

            os.system(
                "python 4_Feature_Engineering/feature_scripts/macd_calculation.py"
            )

            os.system(
                "python 4_Feature_Engineering/feature_scripts/bollinger_bands.py"
            )

            os.system(
                "python 4_Feature_Engineering/feature_scripts/volatility.py"
            )

            print("Feature Engineering Completed")

        elif choice == "4":

            os.system(
                "python 5_Machine_Learning/training_scripts/train_random_forest.py"
            )

        elif choice == "5":

            os.system(
                "python 5_Machine_Learning/training_scripts/train_xgboost.py"
            )

        elif choice == "6":

            os.system(
                "python 5_Machine_Learning/training_scripts/train_lstm.py"
            )

        elif choice == "7":

            os.system(
                "python 6_Portfolio_Analysis/portfolio_scripts/portfolio_return.py"
            )

            os.system(
                "python 6_Portfolio_Analysis/portfolio_scripts/risk_analysis.py"
            )

            os.system(
                "python 6_Portfolio_Analysis/portfolio_scripts/profit_loss.py"
            )

            os.system(
                "python 6_Portfolio_Analysis/portfolio_scripts/portfolio_growth.py"
            )

            print("Portfolio Analysis Completed")

        elif choice == "8":

            os.system(
                "python 7_Sentiment_Analysis/sentiment_scripts/sentiment_analysis.py"
            )

        elif choice == "9":

            os.system(
                "python 10_Model_Deployment/flask_api/app.py"
            )

        elif choice == "10":

            os.system(
                "streamlit run 10_Model_Deployment/streamlit_app/app.py"
            )

        elif choice == "11":

            print(
                "\nOpen file manually:"
            )

            print(
                "9_PowerBI_Dashboard/stock_market_dashboard.pbix"
            )

        elif choice == "12":

            print("\nProject Closed Successfully")
            break

        else:

            print("\nInvalid Choice")

    except Exception as e:

        print(f"\nError: {e}")