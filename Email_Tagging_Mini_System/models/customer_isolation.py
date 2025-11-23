# models/customer_isolation.py
from collections import defaultdict

class CustomerIsolation:
    def __init__(self):
        self.customer_tags = defaultdict(set)

    def build(self, emails):
        for e in emails:
            self.customer_tags[e["customer_id"]].add(e["tag"])

    def get(self, customer_id):
        return list(self.customer_tags.get(customer_id, []))
