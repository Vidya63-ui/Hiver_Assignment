"""
Analyze sentiment analysis results and generate reports.
"""
import json
import pandas as pd
from collections import Counter

def analyze_consistency(dataset_name="small_dataset"):
    """Analyze consistency of sentiment predictions."""
    result_file = f"results/sentiment_results_{dataset_name}.json"
    try:
        with open(result_file, "r") as f:
            results = json.load(f)
    except FileNotFoundError:
        # Try default filename for backward compatibility
        try:
            with open("results/sentiment_results.json", "r") as f:
                results = json.load(f)
        except FileNotFoundError:
            print(f"Error: {result_file} not found. Run test_sentiment.py first.")
            return
    
    print("=" * 80)
    print(f"Sentiment Analysis Consistency Report - {dataset_name}")
    print("=" * 80)
    
    # Basic statistics
    sentiments = [r["predicted_sentiment"] for r in results]
    confidences = [r["confidence"] for r in results]
    
    sentiment_counts = Counter(sentiments)
    avg_confidence = sum(confidences) / len(confidences) if confidences else 0
    
    print(f"\nTotal Emails Analyzed: {len(results)}")
    print(f"\nSentiment Distribution:")
    for sentiment, count in sentiment_counts.most_common():
        percentage = (count / len(results)) * 100
        print(f"  {sentiment.capitalize()}: {count} ({percentage:.1f}%)")
    
    print(f"\nConfidence Statistics:")
    print(f"  Average: {avg_confidence:.2f}")
    print(f"  Min: {min(confidences):.2f}")
    print(f"  Max: {max(confidences):.2f}")
    
    # Low confidence cases
    low_conf = [r for r in results if r["confidence"] < 0.6]
    if low_conf:
        print(f"\n⚠ Low Confidence Cases (< 0.6): {len(low_conf)}")
        for case in low_conf:
            print(f"  Email {case['email_id']}: {case['predicted_sentiment']} "
                  f"(confidence: {case['confidence']:.2f})")
    
    # High confidence cases
    high_conf = [r for r in results if r["confidence"] >= 0.8]
    print(f"\n✓ High Confidence Cases (≥ 0.8): {len(high_conf)}")
    
    # Check for reasoning quality
    print(f"\nReasoning Analysis:")
    reasoning_lengths = [len(r.get("reasoning", "")) for r in results]
    avg_reasoning_length = sum(reasoning_lengths) / len(reasoning_lengths) if reasoning_lengths else 0
    print(f"  Average reasoning length: {avg_reasoning_length:.0f} characters")
    
    # Show sample reasonings
    print(f"\nSample Reasonings:")
    for i, result in enumerate(results[:3], 1):
        print(f"\n  Email {result['email_id']}:")
        print(f"    Sentiment: {result['predicted_sentiment']}")
        print(f"    Reasoning: {result.get('reasoning', 'N/A')[:100]}...")

def compare_with_evaluations(dataset_name="small_dataset"):
    """Compare predictions with manual evaluations if available."""
    eval_file = f"results/manual_evaluations_{dataset_name}.json"
    try:
        with open(eval_file, "r") as f:
            evaluations = json.load(f)
    except FileNotFoundError:
        # Try default filename for backward compatibility
        try:
            with open("results/manual_evaluations.json", "r") as f:
                evaluations = json.load(f)
        except FileNotFoundError:
            print(f"\nNo manual evaluations found. Run evaluate_sentiment.py to create evaluations.")
            return
    
    print("\n" + "=" * 80)
    print("Prediction vs Manual Evaluation Comparison")
    print("=" * 80)
    
    total = len(evaluations)
    correct = sum(1 for e in evaluations if e["is_correct"])
    accuracy = (correct / total) * 100 if total > 0 else 0
    
    print(f"\nAccuracy: {correct}/{total} ({accuracy:.1f}%)")
    
    # Confusion matrix
    confusion = {}
    for eval_item in evaluations:
        pred = eval_item["predicted_sentiment"]
        true = eval_item["correct_sentiment"]
        key = f"{pred} → {true}"
        confusion[key] = confusion.get(key, 0) + 1
    
    print("\nConfusion Analysis:")
    for pattern, count in sorted(confusion.items(), key=lambda x: -x[1]):
        if "→" in pattern and not pattern.startswith(pattern.split("→")[0].strip() + " →"):
            print(f"  {pattern}: {count}")

if __name__ == "__main__":
    import sys
    
    # Allow dataset selection via command line argument
    if len(sys.argv) > 1:
        dataset_name = sys.argv[1].replace("data/", "").replace(".csv", "").replace("small_dataset", "small_dataset").replace("large_dataset", "large_dataset")
    else:
        dataset_name = "small_dataset"
    
    analyze_consistency(dataset_name)
    compare_with_evaluations(dataset_name)

