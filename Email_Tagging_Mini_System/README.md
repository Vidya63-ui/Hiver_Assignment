1️⃣ Approach

Built a customer-specific text classification system.

Each email is represented as subject + body and mapped to a tag.

The workflow:

Train a separate ML model per customer.

Predict tags on new emails using the correct customer model.

Apply patterns and anti-patterns to improve prediction reliability.

2️⃣ Model / Prompt

ML baseline: TfidfVectorizer + LogisticRegression

Converts email text to TF-IDF vectors

Logistic Regression predicts the most likely tag

Optional LLM prompt-based classifier (if using OpenAI or local LLaMA):

Prompts the model with allowed tags

Outputs JSON with predicted tag + confidence

3️⃣ Customer Isolation

Customer isolation ensures tags from one customer never leak to another customer’s model.

Implementation:

Separate model per customer → only sees that customer’s emails during training

CustomerIsolation class tracks allowed tags

PatternImprover corrects predictions while respecting allowed tags

4️⃣ Error Analysis

Observed accuracy: ~16–20% on small test dataset

Reason for low accuracy:

Very small dataset (only 60 training emails) → models cannot learn robust patterns

Generic words (e.g., “not working”, “issue”) confuse the model

Examples of misclassification:

"Can't login" predicted as "general_issue" instead of "auth_issue"

"Permissions denied" predicted incorrectly because similar words appear in multiple tags

5️⃣ End-to-End Script / Notebook

example_usage.py runs:

Load large training dataset

Train customer-specific ML models

Learn patterns and anti-patterns

Test on small dataset

Output predicted vs. true tags and accuracy

6️⃣ 3 Major Improvements for Production

Increase training data & augment

Add more emails per customer or generate synthetic examples to cover edge cases.

Use an LLM classifier or fine-tuned transformer

Replace Logistic Regression with a more powerful model for better contextual understanding.

Advanced pattern & anti-pattern rules

Incorporate n-grams, regex patterns, and confidence thresholds

Could add a fallback mechanism for uncertain predictions (e.g., “requires manual review”).