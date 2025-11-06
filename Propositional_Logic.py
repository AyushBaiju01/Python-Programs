class Rule:
    def __init__(self, antecedents, consequent):
        self.antecedents = antecedents  # List of antecedents
        self.consequent = consequent    # Single consequent

    def evaluate(self, knowledge_base):
        # Check if all antecedents are satisfied in the knowledge base
        return all(antecedents in knowledge_base.facts for antecedents in self.antecedents)
    

class KnowledgeBase:
    def __init__(self):
        self.facts = set()  # Set of known facts
        self.rules = []     # List of inference rules

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, rule):
        self.rules.append(rule)

    def infer_all(self):
        # Forward Chaining: repeatedly apply rules until no new fatcs are added.
        added = True
        while added:
            added = False
            for rule in self.rules:
                if rule.evaluate(self) and rule.consequent not in self.facts:
                    self.facts.add(rule.consequent)
                    added = True

    def evaluate(self, query):
        # if query already a known fact
        if query in self.facts:
            return True
        # Try to infer new facts
        self.infer_all()
        return query in self.facts
    
# Example usage
if __name__ == "__main__":
    kb = KnowledgeBase()
    
    # Adding facts
    kb.add_fact("A")
    kb.add_fact("B")
    
    # Adding rules
    rule1 = Rule(["A", "B"], "C")  # If A and B are ture, then C is true
    rule2 = Rule(["C"], "D")       # If C is true, then D is true
    rule3 = Rule(["D"], "E")       # If D is true, then E is true

    kb.add_rule(rule1)
    kb.add_rule(rule2)
    kb.add_rule(rule3)

    # Queries to check
    queries = ["D", "E"]
    for query in queries:
        result = kb.evaluate(query)
        print(f"Is '{query}' true? {result}")

    print("Final Facts:", sorted(kb.facts))
