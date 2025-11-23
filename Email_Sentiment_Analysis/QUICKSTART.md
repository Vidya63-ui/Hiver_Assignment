# Quick Start Guide

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ensure Ollama is running with llama3.2:**
   ```bash
   ollama pull llama3.2
   ```

## Workflow

### Step 1: Test Sentiment Analysis

**Small dataset (12 emails) - Recommended to start:**
```bash
python test_sentiment.py data/small_dataset.csv
```

**Large dataset (60 emails) - For comprehensive testing:**
```bash
python test_sentiment.py data/large_dataset.csv
```

This generates `results/sentiment_results_{dataset_name}.json` with:
- Predicted sentiment for each email
- Confidence scores
- Reasoning (for debugging)
- Customer ID and tags for context

### Step 2: Evaluate Accuracy
Manually evaluate each prediction:

**Small dataset:**
```bash
python evaluate_sentiment.py small_dataset
```

**Large dataset:**
```bash
python evaluate_sentiment.py large_dataset
```

Choose option 1, then:
- Review each email and prediction (with customer context)
- Mark as correct (y) or incorrect (n)
- If incorrect, provide the correct sentiment
- Add optional notes

This generates:
- `results/manual_evaluations_{dataset_name}.json` - Your evaluations
- `results/improvement_suggestions_{dataset_name}.json` - AI-generated suggestions

### Step 3: Analyze Results
View consistency and accuracy reports:

**Small dataset:**
```bash
python analyze_results.py small_dataset
```

**Large dataset:**
```bash
python analyze_results.py large_dataset
```

## Expected Output

After Step 1, you'll see:
```
Email 1: Great support!
Body: Thank you for resolving my issue quickly.
Sentiment: POSITIVE
Confidence: 0.95
Reasoning: The email expresses gratitude...
```

After Step 2, you'll see:
```
Evaluation Summary
Total Emails: 10
Correct Predictions: 8
Incorrect Predictions: 2
Accuracy: 80.0%
```

## Improving the Prompt

1. Review `results/improvement_suggestions.json`
2. Edit `models/sentiment_model.py` - modify the prompt in the `predict()` method
3. Re-run Step 1 to test improvements
4. Re-evaluate (Step 2) to measure improvement

## Tips

- **Consistency**: Run the same email multiple times to check if results are consistent
- **Confidence**: Low confidence scores (< 0.6) may indicate ambiguous cases
- **Reasoning**: Use reasoning to understand why the model made certain predictions
- **Edge Cases**: Pay attention to neutral vs. negative (complaints can be neutral if factual)

