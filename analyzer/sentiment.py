"""Sentiment analysis module using TextBlob and VADER."""

from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def analyze_sentiment(text: str) -> dict:
    """
    Analyze sentiment using both TextBlob and VADER.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Dictionary with sentiment analysis results
    """
    # TextBlob analysis
    blob = TextBlob(text)
    textblob_polarity = blob.sentiment.polarity  # -1 to 1
    textblob_subjectivity = blob.sentiment.subjectivity  # 0 to 1
    
    # VADER analysis (better for social media/informal text)
    vader = SentimentIntensityAnalyzer()
    vader_scores = vader.polarity_scores(text)
    
    # Determine overall sentiment label
    compound = vader_scores['compound']
    if compound >= 0.05:
        sentiment_label = "positive"
    elif compound <= -0.05:
        sentiment_label = "negative"
    else:
        sentiment_label = "neutral"
    
    # Calculate confidence based on VADER compound score
    confidence = abs(compound)
    
    return {
        "sentiment": sentiment_label,
        "confidence": round(confidence, 2),
        "polarity": round(textblob_polarity, 2),
        "subjectivity": round(textblob_subjectivity, 2),
        "vader_scores": {
            "positive": round(vader_scores['pos'], 2),
            "negative": round(vader_scores['neg'], 2),
            "neutral": round(vader_scores['neu'], 2),
            "compound": round(vader_scores['compound'], 2)
        }
    }
