import pandas as pd
from pathlib import Path

from sentiment_analysis import process_sentiment


# ==========================================
# PATH SETUP
# ==========================================

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    BASE_DIR
    / "7_Sentiment_Analysis"
    / "news_data"
    / "stock_news.csv"
)

OUTPUT_DIR = (
    BASE_DIR
    / "7_Sentiment_Analysis"
    / "sentiment_output"
)

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "sentiment_score.csv"


# ==========================================
# LOAD NEWS DATA
# ==========================================

print("Loading stock news dataset...")

df = pd.read_csv(INPUT_FILE)

print("Dataset loaded successfully.")


# ==========================================
# SENTIMENT ANALYSIS
# ==========================================

df = process_sentiment(df)


# ==========================================
# SAVE OUTPUT
# ==========================================

df.to_csv(OUTPUT_FILE, index=False)

print("\nSentiment output saved successfully.")
print("Output File:", OUTPUT_FILE)