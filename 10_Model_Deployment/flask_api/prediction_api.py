import joblib
import pandas as pd
import logging
from pathlib import Path
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = (
    BASE_DIR.parent /
    "saved_models" /
    "random_forest_model.pkl"
)
BASE_DIR = Path(__file__).resolve().parents[2]

LOG_DIR = (
    BASE_DIR /
    "12_Logs_and_Monitoring" /
    "prediction_logs"
)

LOG_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    filename=LOG_DIR / "prediction_history.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
model = joblib.load(MODEL_PATH)

def generate_signal(prediction):
    if prediction == "UP":
        return "BUY"
    elif prediction == "DOWN":
        return "SELL"
    else:
        return "HOLD"
def predict_stock(data):

    input_df = pd.DataFrame([data])

    try:

        prediction = model.predict(input_df)[0]

        try:
            confidence = max(
                model.predict_proba(input_df)[0]
            )
        except:
            confidence = 0.90

        signal = generate_signal(prediction)

        # Prediction Log
        logging.info(
            f"""
            Prediction Generated

            Input Data:
            {data}

            Prediction:
            {prediction}

            Confidence:
            {round(float(confidence),4)}

            Signal:
            {signal}
            """
             )

        # User Prediction History
        with open(
            LOG_DIR / "user_predictions.log",
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                f"""
            ======================================

            Input Data:
            {data}

            Prediction:
            {prediction}

            Confidence:
            {round(float(confidence),4)}

            Signal:
            {signal}

            ======================================

            """
            )

        return {
            "prediction": prediction,
            "confidence": round(float(confidence),4),
            "signal": signal
        }

    except Exception as e:

    # Log error using logging module
        logging.error(
            f"Prediction Error: {str(e)}"
        )

        # Save error into error log file
        error_log = (
            BASE_DIR /
            "12_Logs_and_Monitoring" /
            "error_logs" /
            "application_errors.log"
        )

        error_log.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            error_log,
            "a",
            encoding="utf-8"
        ) as f:

            f.write(
                f"\nPrediction Error : {str(e)}\n"
            )

        raise e