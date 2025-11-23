import pandas as pd
from models.sentiment_model import SentimentAnalyzer

# Use the correct filename
test_emails = pd.read_csv("data/test_emails.csv").to_dict(orient="records")

analyzer = SentimentAnalyzer(model_name="llama3.2")

for email in test_emails:
    text = email["subject"] + " " + email["body"]
    result = analyzer.predict(text)
    print(result)