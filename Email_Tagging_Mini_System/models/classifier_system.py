# models/classifier_system.py
from models.llm_classifier import LLMClassifier
from models.pattern_improver import PatternImprover
from models.customer_isolation import CustomerIsolation

class EmailClassifierSystem:
    def __init__(self, model_version="llama3.2"):
        self.iso = CustomerIsolation()
        self.patterns = PatternImprover()
        self.model_version = model_version
        self.llm_models = {}       # customer_id → LLMClassifier

    def train(self, emails):
        # Build customer isolation mapping
        self.iso.build(emails)

        preds = []
        truths = []

        # First pass: Use simple baseline to learn patterns
        for e in emails:
            cust = e["customer_id"]
            tag = e["tag"]
            truths.append(tag)

            # baseline: training data itself
            baseline_pred = tag
            preds.append(baseline_pred)

        self.patterns.learn(emails, preds, truths)

        # Build one LLM model per customer
        for cust, tags in self.iso.customer_tags.items():
            self.llm_models[cust] = LLMClassifier(
                allowed_tags=list(tags),
                model=self.model_version
            )

    def predict(self, email_obj):
        cust = email_obj["customer_id"]
        subject = email_obj["subject"]
        body = email_obj["body"]

        allowed_tags = self.iso.get(cust)

        # 1. LLM prediction with confidence
        llm_tag, confidence = self.llm_models[cust].predict(subject, body)

        # 2. Pattern improver correction
        final_tag = self.patterns.improve(
            cust,
            subject,
            body,
            llm_tag,
            allowed_tags
        )

        return {
            "final_tag": final_tag,
            "llm_tag": llm_tag,
            "confidence": confidence
        }
