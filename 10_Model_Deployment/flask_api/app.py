from flask import Flask, request, jsonify
from prediction_api import predict_stock
import logging
from pathlib import Path
app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parents[2]

ERROR_DIR = (
    BASE_DIR /
    "12_Logs_and_Monitoring" /
    "error_logs"
)

ERROR_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=ERROR_DIR / "api_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
@app.route("/")
def home():
    return jsonify({
        "message":"Stock Prediction API Running"
    })

@app.route("/api/predict", methods=["POST"])
def prediction():

    # data = request.json

    # result = predict_stock(data)

    # return jsonify(result)
    try:

        data = request.json

        result = predict_stock(data)

        return jsonify(result)

    except Exception as e:

        logging.error(
            f"""
            API Error

            Request Data:
            {request.json}

            Error:
            {str(e)}
            """
                    )

        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(debug=True)