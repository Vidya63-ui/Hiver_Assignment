# models/pattern_improver.py
import re

class PatternImprover:
    def __init__(self):
        self.patterns = {}
        self.antipatterns = {}

    def _init_customer(self, cust, tag):
        self.patterns.setdefault(cust, {}).setdefault(tag, [])
        self.antipatterns.setdefault(cust, {}).setdefault(tag, [])

    def learn(self, emails, preds, truths):
        for email, pred, truth in zip(emails, preds, truths):
            cust = email["customer_id"]
            text = (email["subject"] + " " + email["body"]).lower()
            words = re.findall(r"\w+", text)

            self._init_customer(cust, pred)
            self._init_customer(cust, truth)

            if pred == truth:
                for w in words[:4]:
                    if len(w) > 4:
                        self.patterns[cust][truth].append(w)
            else:
                for w in words[:4]:
                    if len(w) > 4:
                        self.antipatterns[cust][pred].append(w)

    def improve(self, cust, subject, body, predicted_tag, allowed_tags):
        text = (subject + " " + body).lower()

        for anti in self.antipatterns.get(cust, {}).get(predicted_tag, []):
            if anti in text:
                for tag in allowed_tags:
                    if tag != predicted_tag:
                        return tag
                return predicted_tag

        return predicted_tag
