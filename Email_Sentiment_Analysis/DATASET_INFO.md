# Dataset Information

## Overview

This project uses customer support email datasets to evaluate sentiment analysis prompts. The datasets contain real-world support scenarios from Hiver customers.

## Dataset Structure

Both datasets follow the same structure:

| Column | Description | Example |
|--------|-------------|---------|
| `email_id` | Unique identifier | 1, 2, 3... |
| `customer_id` | Customer identifier | CUST_A, CUST_B... |
| `subject` | Email subject line | "Unable to access shared mailbox" |
| `body` | Email body text | "Hi team, I'm unable to..." |
| `tag` | Issue category (reference only) | "access_issue", "billing" |

**Note**: The `tag` field is for reference only and is NOT used in sentiment analysis. It helps understand the context but sentiment is determined solely from the text content.

## Small Dataset (`data/small_dataset.csv`)

- **Size**: 12 emails
- **Purpose**: Quick testing and initial prompt development
- **Customers**: 4 customers (CUST_A, CUST_B, CUST_C, CUST_D)
- **Categories**: 
  - Access issues
  - Workflow problems
  - Bugs
  - Billing queries
  - Feature requests
  - Setup help requests

**Recommended for**: 
- Initial prompt testing
- Quick iterations
- Understanding basic patterns

## Large Dataset (`data/large_dataset.csv`)

- **Size**: 60 emails
- **Purpose**: Comprehensive evaluation and consistency testing
- **Customers**: 6 customers (CUST_A through CUST_F)
- **Categories**: 
  - Access and authentication issues
  - Workflow and automation problems
  - UI bugs and performance issues
  - Analytics and reporting problems
  - Billing errors
  - Feature requests
  - Setup and configuration help
  - Sync and integration issues

**Recommended for**:
- Thorough evaluation
- Consistency testing
- Final validation
- Production readiness assessment

## Expected Sentiment Distribution

Based on the nature of customer support emails:

- **Negative**: Most emails reporting problems, bugs, or issues
- **Neutral**: Feature requests, setup help, information requests
- **Positive**: Rare in support contexts (may appear in thank-you messages)

## Usage Tips

1. **Start with small dataset**: Use the small dataset for initial prompt development
2. **Validate with large dataset**: Once satisfied, test on the large dataset for consistency
3. **Consider context**: Customer support emails often have negative sentiment due to reported issues
4. **Feature requests**: These may be neutral (polite requests) or negative (frustrated requests)
5. **Help requests**: Usually neutral unless expressing frustration

## Running Analysis

```bash
# Small dataset
python test_sentiment.py data/small_dataset.csv
python evaluate_sentiment.py small_dataset
python analyze_results.py small_dataset

# Large dataset
python test_sentiment.py data/large_dataset.csv
python evaluate_sentiment.py large_dataset
python analyze_results.py large_dataset
```

