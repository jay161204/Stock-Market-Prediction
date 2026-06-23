import pandas as pd

from vader_sentiment import analyze_sentiment


def process_sentiment(df):

    sentiments = []
    scores = []

    for news in df["news_headline"]:

        sentiment, score = analyze_sentiment(news)

        sentiments.append(sentiment)

        scores.append(score)

    df["sentiment"] = sentiments

    df["sentiment_score"] = scores

    print("Sentiment analysis completed successfully.")

    return df