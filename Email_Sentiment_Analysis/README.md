# Email Sentiment Analysis Assignment

This project evaluates LLM-based sentiment analysis for email text, focusing on consistency and debuggability.

## Overview

The assignment implements a sentiment analysis system that:
- Produces sentiment labels: **positive**, **negative**, or **neutral**
- Provides **confidence scores** (0.0 to 1.0)
- Includes **reasoning** (hidden from end-users, available for debugging)

## Project Structure

```
Email_Sentiment_Analysis/
├── data/
│   ├── small_dataset.csv        # 12 test emails (customer support)
│   └── large_dataset.csv        # 60 test emails (customer support)
├── models/
│   └── sentiment_model.py       # SentimentAnalyzer class with improved prompt
├── results/                      # Generated results (created on first run)
│   ├── sentiment_results_small_dataset.json   # Raw predictions for small dataset
│   ├── sentiment_results_large_dataset.json   # Raw predictions for large dataset
│   ├── manual_evaluations_*.json   # Manual accuracy evaluations
│   └── improvement_suggestions_*.json  # AI-generated improvement suggestions
├── test_sentiment.py            # Test sentiment on emails
├── evaluate_sentiment.py        # Manual evaluation interface
├── analyze_results.py           # Results analysis and reporting
└── README.md                    # This file
```

## Datasets

The project includes two datasets of customer support emails:

1. **Small Dataset** (`data/small_dataset.csv`): 12 emails
   - Mix of issues, requests, and feature requests
   - Good for initial testing and quick evaluation

2. **Large Dataset** (`data/large_dataset.csv`): 60 emails
   - Comprehensive set covering various support scenarios
   - Better for thorough evaluation and consistency testing

Each dataset contains:
- `email_id`: Unique identifier
- `customer_id`: Customer identifier
- `subject`: Email subject line
- `body`: Email body text
- `tag`: Issue category (for reference, not used in sentiment analysis)

## Requirements

- Python 3.7+
- pandas
- ollama (for LLM access)
- llama3.2 model (or another compatible model via Ollama)

### Installation

```bash
pip install pandas ollama
```

Make sure Ollama is installed and running with the llama3.2 model:
```bash
ollama pull llama3.2
```

## Usage

### 1. Test Sentiment Analysis

Run sentiment analysis on emails from a dataset:

**Small dataset (12 emails):**
```bash
python test_sentiment.py data/small_dataset.csv
```

**Large dataset (60 emails):**
```bash
python test_sentiment.py data/large_dataset.csv
```

**Default (uses small dataset):**
```bash
python test_sentiment.py
```

This will:
- Analyze each email's sentiment
- Display predictions with confidence scores and reasoning
- Show customer ID and tags for context
- Save results to `results/sentiment_results_{dataset_name}.json`
- Display summary statistics including sentiment distribution by tag

### 2. Evaluate Accuracy

Manually evaluate the predictions:

**Small dataset:**
```bash
python evaluate_sentiment.py small_dataset
```

**Large dataset:**
```bash
python evaluate_sentiment.py large_dataset
```

Choose option 1 to:
- Review each prediction with customer context
- Mark predictions as correct/incorrect
- Provide ground truth for incorrect predictions
- Add notes for debugging

The evaluation will:
- Calculate accuracy metrics
- Analyze error patterns
- Generate improvement suggestions
- Save evaluations to `results/manual_evaluations_{dataset_name}.json`

### 3. Analyze Results

Generate consistency and accuracy reports:

**Small dataset:**
```bash
python analyze_results.py small_dataset
```

**Large dataset:**
```bash
python analyze_results.py large_dataset
```

This provides:
- Sentiment distribution statistics
- Confidence score analysis
- Reasoning quality assessment
- Comparison with manual evaluations

## Sentiment Analysis Prompt

The current prompt (in `models/sentiment_model.py`) is designed to:

1. **Produce consistent sentiment**: Clear criteria for positive/negative/neutral
2. **Provide confidence scores**: 0.0 to 1.0 scale
3. **Include reasoning**: Explanations for debugging (hidden from end-users)

### Key Features of the Prompt:

- Explicit instructions for sentiment classification
- Confidence scoring guidelines
- Reasoning requirements for debugging
- Examples of what constitutes each sentiment type

## Evaluation Criteria

When evaluating, consider:

1. **Consistency**: Does the model produce the same sentiment for similar emails?
2. **Accuracy**: Does the predicted sentiment match the actual sentiment?
3. **Confidence Calibration**: Are high-confidence predictions more likely to be correct?
4. **Reasoning Quality**: Does the reasoning help understand why a sentiment was chosen?

## Improving the Prompt

After evaluation, review `results/improvement_suggestions.json` for:
- Error patterns identified
- Specific suggestions for prompt modifications
- Examples of problematic cases

Common improvements might include:
- Adding more specific examples
- Clarifying edge cases (e.g., neutral vs. negative for complaints)
- Adjusting confidence scoring criteria
- Refining reasoning requirements

## Example Output

```
Email 1 (Customer: CUST_A): Unable to access shared mailbox
Body: Hi team, I'm unable to access the shared mailbox for our support team...
Tag: access_issue
Sentiment: NEGATIVE
Confidence: 0.85
Reasoning: The email reports a problem (permission error) and requests help...
```

## Dataset Details

### Small Dataset (12 emails)
- **Purpose**: Quick testing and initial evaluation
- **Categories**: Access issues, workflow problems, bugs, billing, feature requests
- **Use case**: Start here for initial prompt development

### Large Dataset (60 emails)
- **Purpose**: Comprehensive evaluation and consistency testing
- **Categories**: Wide variety of support scenarios across 6 customers
- **Use case**: Thorough evaluation after initial prompt refinement

## Next Steps

1. Run `test_sentiment.py` to get initial predictions
2. Run `evaluate_sentiment.py` to manually evaluate accuracy
3. Review `results/improvement_suggestions.json` for modifications
4. Update the prompt in `models/sentiment_model.py` based on suggestions
5. Re-test and iterate

## Notes

- The reasoning field is included in results but should be hidden from end-users in production
- Confidence scores help identify uncertain predictions that may need review
- Manual evaluation is crucial for understanding model limitations and improving consistency

