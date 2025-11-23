"""
Helper script to generate deliverables for the assignment.
Generates a summary of prompt versions and results.
"""
import json
import os
import sys
from datetime import datetime

def load_results(dataset_name):
    """Load sentiment analysis results."""
    result_file = f"results/sentiment_results_{dataset_name}.json"
    try:
        with open(result_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def load_evaluations(dataset_name):
    """Load manual evaluations."""
    eval_file = f"results/manual_evaluations_{dataset_name}.json"
    try:
        with open(eval_file, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def generate_prompt_summary():
    """Extract and summarize the current prompt."""
    try:
        with open("models/sentiment_model.py", "r") as f:
            content = f.read()
        
        # Find the prompt section
        start_marker = 'prompt = f"""'
        end_marker = '"""'
        
        start_idx = content.find(start_marker)
        if start_idx == -1:
            return "Prompt not found in expected format"
        
        start_idx += len(start_marker)
        end_idx = content.find(end_marker, start_idx)
        
        if end_idx == -1:
            return "Prompt end marker not found"
        
        prompt = content[start_idx:end_idx].strip()
        return prompt
    except Exception as e:
        return f"Error reading prompt: {e}"

def calculate_metrics(results, evaluations=None):
    """Calculate metrics from results."""
    if not results:
        return None
    
    metrics = {
        "total_emails": len(results),
        "sentiment_distribution": {},
        "avg_confidence": 0.0,
        "accuracy": None
    }
    
    # Sentiment distribution
    sentiments = [r["predicted_sentiment"] for r in results]
    for sentiment in ["positive", "negative", "neutral"]:
        count = sentiments.count(sentiment)
        metrics["sentiment_distribution"][sentiment] = {
            "count": count,
            "percentage": (count / len(results)) * 100 if results else 0
        }
    
    # Average confidence
    confidences = [r["confidence"] for r in results]
    metrics["avg_confidence"] = sum(confidences) / len(confidences) if confidences else 0
    
    # Accuracy (if evaluations available)
    if evaluations:
        correct = sum(1 for e in evaluations if e.get("is_correct", False))
        metrics["accuracy"] = {
            "correct": correct,
            "total": len(evaluations),
            "percentage": (correct / len(evaluations)) * 100 if evaluations else 0
        }
    
    return metrics

def generate_deliverables_summary(dataset_name="small_dataset"):
    """Generate a summary document for deliverables."""
    
    print("=" * 80)
    print("Generating Deliverables Summary")
    print("=" * 80)
    print()
    
    # Load data
    results = load_results(dataset_name)
    evaluations = load_evaluations(dataset_name)
    prompt = generate_prompt_summary()
    
    # Calculate metrics
    metrics = calculate_metrics(results, evaluations)
    
    # Generate summary
    summary = []
    summary.append("# Deliverables Summary")
    summary.append(f"\nGenerated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    summary.append(f"Dataset: {dataset_name}")
    summary.append("\n" + "=" * 80)
    
    # Prompt Section
    summary.append("\n## Current Prompt")
    summary.append("\n```")
    summary.append(prompt)
    summary.append("```")
    summary.append(f"\nLocation: `models/sentiment_model.py`")
    
    # Results Section
    if metrics:
        summary.append("\n## Results Summary")
        summary.append(f"\n**Total Emails Analyzed**: {metrics['total_emails']}")
        
        summary.append("\n### Sentiment Distribution")
        for sentiment, data in metrics["sentiment_distribution"].items():
            summary.append(f"- **{sentiment.capitalize()}**: {data['count']} ({data['percentage']:.1f}%)")
        
        summary.append(f"\n**Average Confidence**: {metrics['avg_confidence']:.2f}")
        
        if metrics.get("accuracy"):
            acc = metrics["accuracy"]
            summary.append(f"\n**Accuracy**: {acc['correct']}/{acc['total']} ({acc['percentage']:.1f}%)")
    
    # Evaluation Section
    if evaluations:
        summary.append("\n## Evaluation Details")
        
        errors = [e for e in evaluations if not e.get("is_correct", False)]
        if errors:
            summary.append(f"\n**Errors Found**: {len(errors)}")
            summary.append("\n### Error Patterns")
            
            # Group errors by pattern
            error_patterns = {}
            for error in errors:
                pattern = f"{error['predicted_sentiment']} → {error['correct_sentiment']}"
                if pattern not in error_patterns:
                    error_patterns[pattern] = []
                error_patterns[pattern].append(error)
            
            for pattern, error_list in sorted(error_patterns.items(), key=lambda x: -len(x[1])):
                summary.append(f"\n**{pattern}** ({len(error_list)} cases):")
                for err in error_list[:3]:  # Show first 3 examples
                    summary.append(f"  - Email {err['email_id']}: '{err['subject']}'")
    
    # Files Section
    summary.append("\n## Generated Files")
    summary.append("\n### Results Files")
    if results:
        summary.append(f"- `results/sentiment_results_{dataset_name}.json` - Raw predictions")
    if evaluations:
        summary.append(f"- `results/manual_evaluations_{dataset_name}.json` - Manual evaluations")
    
    summary.append("\n### Documentation")
    summary.append("- `PROMPT_VERSIONS.md` - Prompt v1 and v2 documentation")
    summary.append("- `ASSIGNMENT_REPORT.md` - 1-page evaluation report template")
    
    # Instructions
    summary.append("\n## Next Steps")
    summary.append("\n1. Review `PROMPT_VERSIONS.md` and document Prompt v1")
    summary.append("2. After improvements, document Prompt v2 in the same file")
    summary.append("3. Fill in `ASSIGNMENT_REPORT.md` with your findings")
    summary.append("4. Compare v1 and v2 results to quantify improvements")
    
    # Save summary
    output_file = f"DELIVERABLES_SUMMARY_{dataset_name}.md"
    with open(output_file, "w") as f:
        f.write("\n".join(summary))
    
    print("\n".join(summary))
    print("\n" + "=" * 80)
    print(f"Summary saved to: {output_file}")
    print("=" * 80)
    
    return output_file

if __name__ == "__main__":
    dataset_name = sys.argv[1] if len(sys.argv) > 1 else "small_dataset"
    generate_deliverables_summary(dataset_name)

