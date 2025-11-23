# Sentiment Analysis Prompt Versions

## Prompt v1 (Initial Version)

This is the initial prompt used for sentiment analysis evaluation.

### Prompt Text

```
You are an expert sentiment analysis assistant. Analyze the sentiment of the following email text.

Email Text:
{text}

Instructions:
1. Determine the sentiment: "positive", "negative", or "neutral"
2. Assign a confidence score between 0.0 and 1.0 (where 1.0 is completely certain)
3. Provide a brief reasoning explaining your decision (this will be used for debugging but not shown to end-users)

Consider:
- Positive: gratitude, praise, satisfaction, enthusiasm, appreciation
- Negative: complaints, frustration, criticism, disappointment, anger
- Neutral: factual statements, requests, questions without emotional tone, mixed emotions

Return ONLY a valid JSON object with this exact structure (no additional text):
{
    "sentiment": "positive|negative|neutral",
    "confidence": 0.0-1.0,
    "reasoning": "brief explanation of why this sentiment was chosen"
}

JSON:
```

**Note**: `{text}` is replaced with the actual email text during execution.

### Location
File: `models/sentiment_model.py` (lines 47-69)

### Key Features
- Clear sentiment categories (positive/negative/neutral)
- Confidence scoring (0.0-1.0)
- Reasoning for debugging
- JSON output format
- Examples of each sentiment type

---

## Prompt v2 (Improved Version)

**Note**: After running evaluations and identifying issues, update this section with your improved prompt.

### Changes from v1
- [To be filled after evaluation]
- [To be filled after evaluation]

### Improved Prompt Text

```
[To be filled after evaluation - copy your improved prompt here]
```

### Location
File: `models/sentiment_model.py` (lines 47-69) - after updating

### Improvements Made
1. [List specific improvements]
2. [List specific improvements]
3. [List specific improvements]

---

## How to Update Prompt v2

1. Run initial tests: `python test_sentiment.py data/small_dataset.csv`
2. Evaluate results: `python evaluate_sentiment.py small_dataset`
3. Review suggestions: Check `results/improvement_suggestions_small_dataset.json`
4. Edit `models/sentiment_model.py` - update the prompt in the `predict()` method
5. Re-test: `python test_sentiment.py data/small_dataset.csv`
6. Compare results and document improvements here

---

## Results Summary

### Prompt v1 Results
- **Dataset**: [small_dataset / large_dataset]
- **Total Emails**: [number]
- **Accuracy**: [percentage]%
- **Sentiment Distribution**:
  - Positive: [count]
  - Negative: [count]
  - Neutral: [count]
- **Average Confidence**: [score]
- **Key Issues Identified**: [list]

### Prompt v2 Results
- **Dataset**: [small_dataset / large_dataset]
- **Total Emails**: [number]
- **Accuracy**: [percentage]%
- **Sentiment Distribution**:
  - Positive: [count]
  - Negative: [count]
  - Neutral: [count]
- **Average Confidence**: [score]
- **Improvements Achieved**: [list]

---

## Comparison

| Metric | Prompt v1 | Prompt v2 | Improvement |
|--------|-----------|-----------|-------------|
| Accuracy | [%] | [%] | [+X%] |
| Avg Confidence | [score] | [score] | [+X] |
| Positive Accuracy | [%] | [%] | [+X%] |
| Negative Accuracy | [%] | [%] | [+X%] |
| Neutral Accuracy | [%] | [%] | [+X%] |

