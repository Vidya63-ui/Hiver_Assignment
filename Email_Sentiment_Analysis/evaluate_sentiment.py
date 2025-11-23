"""
Evaluate sentiment analysis results manually and propose improvements.
"""
import json
import pandas as pd
from datetime import datetime

def load_results(dataset_name="small_dataset"):
    """
    Load sentiment analysis results.
    
    Args:
        dataset_name: Name of the dataset (default: "small_dataset")
    """
    result_file = f"results/sentiment_results_{dataset_name}.json"
    try:
        with open(result_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        # Try default filename for backward compatibility
        try:
            with open("results/sentiment_results.json", "r") as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: {result_file} not found. Run test_sentiment.py first.")
            print("\nAvailable result files:")
            import os
            if os.path.exists("results"):
                for f in os.listdir("results"):
                    if f.startswith("sentiment_results") and f.endswith(".json"):
                        print(f"  - {f}")
            return None

def evaluate_accuracy(dataset_name="small_dataset"):
    """
    Manual evaluation interface for sentiment analysis results.
    Allows user to mark each prediction as correct/incorrect and provide ground truth.
    
    Args:
        dataset_name: Name of the dataset (default: "small_dataset")
    """
    results = load_results(dataset_name)
    if not results:
        return
    
    print("=" * 80)
    print("Manual Sentiment Analysis Evaluation")
    print("=" * 80)
    print("\nFor each email, review the prediction and mark it as correct or incorrect.")
    print("If incorrect, provide the correct sentiment.\n")
    
    evaluations = []
    
    for result in results:
        email_id = result["email_id"]
        customer_id = result.get("customer_id", "N/A")
        subject = result["subject"]
        body = result["body"]
        tag = result.get("tag", "")
        predicted = result["predicted_sentiment"]
        confidence = result["confidence"]
        reasoning = result.get("reasoning", "")
        
        print(f"\n{'='*80}")
        print(f"Email {email_id} (Customer: {customer_id})")
        print(f"{'='*80}")
        print(f"Subject: {subject}")
        print(f"Body: {body}")
        if tag:
            print(f"Tag: {tag}")
        print(f"\nPredicted Sentiment: {predicted.upper()}")
        print(f"Confidence: {confidence:.2f}")
        print(f"Reasoning: {reasoning}")
        print(f"\n{'='*80}")
        
        # Get user evaluation
        while True:
            is_correct = input("\nIs this prediction correct? (y/n): ").strip().lower()
            if is_correct in ['y', 'yes']:
                correct_sentiment = predicted
                is_correct_bool = True
                break
            elif is_correct in ['n', 'no']:
                is_correct_bool = False
                while True:
                    correct_sentiment = input("What is the correct sentiment? (positive/negative/neutral): ").strip().lower()
                    if correct_sentiment in ['positive', 'negative', 'neutral']:
                        break
                    print("Invalid input. Please enter: positive, negative, or neutral")
                break
            else:
                print("Please enter 'y' or 'n'")
        
        # Optional: Get notes
        notes = input("Any notes about this prediction? (press Enter to skip): ").strip()
        
        evaluations.append({
            "email_id": email_id,
            "customer_id": customer_id,
            "subject": subject,
            "body": body,
            "tag": tag,
            "predicted_sentiment": predicted,
            "correct_sentiment": correct_sentiment,
            "is_correct": is_correct_bool,
            "confidence": confidence,
            "reasoning": reasoning,
            "notes": notes,
            "evaluated_at": datetime.now().isoformat()
        })
        
        print("\n✓ Evaluation saved for this email")
    
    # Save evaluations
    eval_file = f"results/manual_evaluations_{dataset_name}.json"
    with open(eval_file, "w") as f:
        json.dump(evaluations, f, indent=2)
    
    # Calculate accuracy metrics
    total = len(evaluations)
    correct = sum(1 for e in evaluations if e["is_correct"])
    accuracy = (correct / total) * 100 if total > 0 else 0
    
    print("\n" + "=" * 80)
    print("Evaluation Summary")
    print("=" * 80)
    print(f"Total Emails: {total}")
    print(f"Correct Predictions: {correct}")
    print(f"Incorrect Predictions: {total - correct}")
    print(f"Accuracy: {accuracy:.1f}%")
    
    # Analyze errors
    errors = [e for e in evaluations if not e["is_correct"]]
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for error in errors:
            print(f"  Email {error['email_id']}: Predicted '{error['predicted_sentiment']}' "
                  f"but should be '{error['correct_sentiment']}'")
            if error['notes']:
                print(f"    Note: {error['notes']}")
    
    # Sentiment-wise accuracy
    print("\nAccuracy by Sentiment:")
    for sentiment in ['positive', 'negative', 'neutral']:
        sentiment_evals = [e for e in evaluations if e["correct_sentiment"] == sentiment]
        if sentiment_evals:
            sentiment_correct = sum(1 for e in sentiment_evals if e["is_correct"])
            sentiment_acc = (sentiment_correct / len(sentiment_evals)) * 100
            print(f"  {sentiment.capitalize()}: {sentiment_correct}/{len(sentiment_evals)} ({sentiment_acc:.1f}%)")
    
    print(f"\n✓ Evaluations saved to {eval_file}")
    
    return evaluations

def generate_improvement_suggestions(dataset_name="small_dataset"):
    """Generate suggestions for improving the sentiment analysis prompt based on evaluations."""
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
            print(f"Error: No evaluations found. Run evaluate_sentiment.py first.")
            return
    
    errors = [e for e in evaluations if not e["is_correct"]]
    
    if not errors:
        print("\n🎉 No errors found! The current prompt is performing well.")
        return
    
    print("\n" + "=" * 80)
    print("Improvement Suggestions")
    print("=" * 80)
    
    # Analyze error patterns
    error_patterns = {}
    for error in errors:
        pattern = f"{error['predicted_sentiment']} → {error['correct_sentiment']}"
        if pattern not in error_patterns:
            error_patterns[pattern] = []
        error_patterns[pattern].append(error)
    
    print("\nError Patterns:")
    for pattern, error_list in error_patterns.items():
        print(f"\n  {pattern} ({len(error_list)} cases):")
        for err in error_list[:3]:  # Show first 3 examples
            print(f"    - Email {err['email_id']}: '{err['subject']}'")
            if err['notes']:
                print(f"      Note: {err['notes']}")
    
    # Generate suggestions
    suggestions = []
    
    # Check for neutral misclassifications
    neutral_errors = [e for e in errors if e["correct_sentiment"] == "neutral" or e["predicted_sentiment"] == "neutral"]
    if neutral_errors:
        suggestions.append({
            "issue": "Neutral sentiment misclassification",
            "suggestion": "Clarify neutral sentiment criteria: factual requests, questions without emotional tone, or mixed emotions should be neutral. Add examples of neutral cases to the prompt."
        })
    
    # Check for positive/negative confusion
    pos_neg_errors = [e for e in errors if (e["predicted_sentiment"] in ["positive", "negative"] and 
                                           e["correct_sentiment"] in ["positive", "negative"])]
    if pos_neg_errors:
        suggestions.append({
            "issue": "Positive/Negative confusion",
            "suggestion": "Strengthen distinction between positive and negative. Emphasize that complaints, problems, and frustrations are negative even if politely worded. Gratitude and satisfaction are positive."
        })
    
    # Check confidence issues
    low_conf_errors = [e for e in errors if e["confidence"] < 0.6]
    if low_conf_errors:
        suggestions.append({
            "issue": "Low confidence on incorrect predictions",
            "suggestion": "The model is uncertain about these cases. Consider adding more context-specific examples or refining the confidence scoring criteria."
        })
    
    print("\n" + "=" * 80)
    print("Proposed Modifications:")
    print("=" * 80)
    
    for i, suggestion in enumerate(suggestions, 1):
        print(f"\n{i}. {suggestion['issue']}")
        print(f"   Suggestion: {suggestion['suggestion']}")
    
    # Save suggestions
    suggestions_file = f"results/improvement_suggestions_{dataset_name}.json"
    with open(suggestions_file, "w") as f:
        json.dump({
            "generated_at": datetime.now().isoformat(),
            "dataset": dataset_name,
            "total_errors": len(errors),
            "suggestions": suggestions,
            "error_details": errors
        }, f, indent=2)
    
    print(f"\n✓ Suggestions saved to {suggestions_file}")

if __name__ == "__main__":
    import sys
    
    # Allow dataset selection via command line argument
    if len(sys.argv) > 1:
        dataset_name = sys.argv[1].replace("data/", "").replace(".csv", "").replace("small_dataset", "small_dataset").replace("large_dataset", "large_dataset")
    else:
        dataset_name = "small_dataset"
    
    print("Choose an option:")
    print("1. Evaluate sentiment predictions")
    print("2. Generate improvement suggestions (requires evaluations)")
    print(f"\nDataset: {dataset_name}")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        evaluate_accuracy(dataset_name)
        print("\n" + "=" * 80)
        generate_improvement_suggestions(dataset_name)
    elif choice == "2":
        generate_improvement_suggestions(dataset_name)
    else:
        print("Invalid choice")

