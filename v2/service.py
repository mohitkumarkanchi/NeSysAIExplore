import networkx as nx
from models import ModelLoader

class LogicService:
    def __init__(self, loader: ModelLoader):
        self.loader = loader
        self.G = nx.MultiDiGraph()

    def get_contextual_clause(self, clauses, index, window=2):
        """Expanding Context: Combines neighboring sentences for deeper meaning."""
        start = max(0, index - window)
        end = min(len(clauses), index + window + 1)
        return " ".join(clauses[start:end])

    def build_logic_graph(self, clauses):
        for i, clause in enumerate(clauses):
            context_clause = self.get_contextual_clause(clauses, i)
            rule_id = f"R{i}"
            self.G.add_node(rule_id, text=clause, context=context_clause, type='rule')

            # Entity Extraction
            doc = self.loader.nlp(clause)
            subjects = [t.text.lower() for t in doc if "subj" in t.dep_]
            for s in subjects:
                self.G.add_node(s, type='entity')
                self.G.add_edge(s, rule_id, label='governed_by')

        # Pairwise Audit with Context
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                # Compare Rule J against the Context of Rule I
                rel = self.loader.get_nli(self.G.nodes[f"R{i}"]['context'], clauses[j])
                if rel == 0:
                    self.G.add_edge(f"R{i}", f"R{j}", label='CONFLICT', color='red')
        
        return self.G

    def run_adversarial_test(self, rule_text):
        """Adversarial Generator: Creates 'mutations' to find loopholes."""
        variants = self.loader.augmenter.augment(rule_text)
        results = []
        for v in variants:
            rel = self.loader.get_nli(rule_text, v)
            if rel == 2: # Neutral means the rule doesn't cover the variation
                results.append(v)
        return results