"""
Test sentiment analysis on emails from the dataset and save results for evaluation.
"""
import pandas as pd
import json
import sys
from datetime import datetime
from models.sentiment_model import SentimentAnalyzer

def test_emails(dataset_path="data/small_dataset.csv"):
    """
    Test sentiment analysis on all emails in the dataset.
    
    Args:
        dataset_path: Path to the CSV file (default: small_dataset.csv)
    """
    # Load test emails
    try:
        df = pd.read_csv(dataset_path)
    except FileNotFoundError:
        print(f"Error: Dataset file '{dataset_path}' not found.")
        print("Available datasets:")
        print("  - data/small_dataset.csv (12 emails)")
        print("  - data/large_dataset.csv (60 emails)")
        return None
    
    # Initialize analyzer
    analyzer = SentimentAnalyzer(model_name="llama3.2")
    
    results = []
    
    print("=" * 80)
    print(f"Testing Sentiment Analysis on {len(df)} Emails")
    print(f"Dataset: {dataset_path}")
    print("=" * 80)
    print()
    
    for idx, row in df.iterrows():
        # Handle different dataset formats
        email_id = row.get("email_id", idx + 1)
        customer_id = row.get("customer_id", "N/A")
        subject = row.get("subject", "")
        body = row.get("body", "")
        tag = row.get("tag", "")
        
        # Combine subject and body for sentiment analysis
        text = f"{subject} {body}".strip()
        
        print(f"Email {email_id} (Customer: {customer_id}): {subject}")
        print(f"Body: {body[:80]}..." if len(body) > 80 else f"Body: {body}")
        if tag:
            print(f"Tag: {tag}")
        
        # Get prediction with reasoning (for debugging)
        result = analyzer.predict(text, include_reasoning=True)
        
        print(f"Sentiment: {result['sentiment'].upper()}")
        print(f"Confidence: {result['confidence']:.2f}")
        print(f"Reasoning: {result.get('reasoning', 'N/A')}")
        print("-" * 80)
        print()
        
        # Store results
        results.append({
            "email_id": int(email_id),
            "customer_id": customer_id,
            "subject": subject,
            "body": body,
            "tag": tag,
            "predicted_sentiment": result["sentiment"],
            "confidence": result["confidence"],
            "reasoning": result.get("reasoning", ""),
            "timestamp": datetime.now().isoformat()
        })
    
    # Save results to JSON for evaluation
    import os
    os.makedirs("results", exist_ok=True)
    
    # Generate output filename based on dataset
    dataset_name = os.path.basename(dataset_path).replace(".csv", "")
    output_file = f"results/sentiment_results_{dataset_name}.json"
    
    with open(output_file, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\nResults saved to {output_file}")
    print(f"\nTotal emails tested: {len(results)}")
    
    # Summary statistics
    sentiment_counts = pd.Series([r["predicted_sentiment"] for r in results]).value_counts()
    avg_confidence = sum(r["confidence"] for r in results) / len(results) if results else 0
    
    print("\nSummary Statistics:")
    print(f"Average Confidence: {avg_confidence:.2f}")
    print("\nSentiment Distribution:")
    for sentiment, count in sentiment_counts.items():
        percentage = (count / len(results)) * 100 if results else 0
        print(f"  {sentiment.capitalize()}: {count} ({percentage:.1f}%)")
    
    # Statistics by tag (if available)
    if results and "tag" in results[0] and results[0]["tag"]:
        print("\nSentiment by Tag:")
        df_results = pd.DataFrame(results)
        tag_sentiment = df_results.groupby(["tag", "predicted_sentiment"]).size().unstack(fill_value=0)
        print(tag_sentiment.to_string())
    
    return results

if __name__ == "__main__":
    # Allow dataset selection via command line argument
    if len(sys.argv) > 1:
        dataset_path = sys.argv[1]
    else:
        # Default to small dataset
        dataset_path = "data/small_dataset.csv"
    
    test_emails(dataset_path)

