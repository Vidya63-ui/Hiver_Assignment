import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from models.customer_isolation import CustomerIsolation
from models.pattern_improver import PatternImprover

# ----------------------------
# Customer-isolated ML functions
# ----------------------------
def train_customer_models(df):
    customer_models = {}
    for cust_id, group in df.groupby("customer_id"):
        print(f"Training model for customer: {cust_id}")

        X = group["subject"] + " " + group["body"]
        y = group["tag"]

        model = Pipeline([
            ("tfidf", TfidfVectorizer()),
            ("clf", LogisticRegression(max_iter=200))
        ])

        model.fit(X, y)
        customer_models[cust_id] = model
    return customer_models

def predict_with_isolation(customer_models, iso, patterns, email):
    cust_id = email["customer_id"]

    if cust_id not in customer_models:
        return {"error": f"No model found for customer {cust_id}"}

    model = customer_models[cust_id]
    allowed_tags = iso.get(cust_id)

    text = str(email["subject"]) + " " + str(email["body"])
    predicted_tag = model.predict([text])[0]

    # Apply PatternImprover correction
    final_tag = patterns.improve(
        cust=cust_id,
        subject=email["subject"],
        body=email["body"],
        predicted_tag=predicted_tag,
        allowed_tags=allowed_tags
    )

    return {
        "customer_id": cust_id,
        "predicted_tag": predicted_tag,
        "final_tag": final_tag
    }

# ----------------------------
# Load datasets
# ----------------------------
large = pd.read_csv("data/large_dataset.csv")  # training
small = pd.read_csv("data/small_dataset.csv")  # testing

# ----------------------------
# Customer Isolation & Pattern Improver
# ----------------------------
iso = CustomerIsolation()
iso.build(large.to_dict(orient="records"))

patterns = PatternImprover()

# First, generate predictions to learn patterns
preds = []
truths = []
emails_list = large.to_dict(orient="records")

# Train ML models first
customer_models = train_customer_models(large)

for email in emails_list:
    predicted_tag = customer_models[email["customer_id"]].predict([email["subject"] + " " + email["body"]])[0]
    preds.append(predicted_tag)
    truths.append(email["tag"])

# Learn patterns / anti-patterns from training data
patterns.learn(emails_list, preds, truths)

# ----------------------------
# Test models on small dataset
# ----------------------------
correct = 0
total = len(small)
print("\n========== TEST RESULTS ==========")

for i, row in small.iterrows():
    email_dict = row.to_dict()
    result = predict_with_isolation(customer_models, iso, patterns, email_dict)

    print(f"\nEmail {row['email_id']}:")
    print(f"Subject: {row['subject']}")
    print(f"True Tag: {row['tag']}")
    print(f"Predicted Tag: {result['predicted_tag']}")
    print(f"Final Tag (after patterns): {result['final_tag']}")

    if result["final_tag"] == row["tag"]:
        correct += 1

accuracy = correct / total
print("\n===================================")
print(f"Final Accuracy on SMALL dataset: {accuracy * 100:.2f}%")
print("===================================\n")
