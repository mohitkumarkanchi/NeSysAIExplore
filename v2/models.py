import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from textattack.augmentation import WordNetAugmenter
import spacy
from constants import NLI_MODEL, SPACY_MODEL

class ModelLoader:
    def __init__(self):
        print("🧠 Loading NLP Models...")
        self.nlp = spacy.load(SPACY_MODEL)
        self.tokenizer = AutoTokenizer.from_pretrained(NLI_MODEL)
        self.model = AutoModelForSequenceClassification.from_pretrained(NLI_MODEL)
        self.augmenter = WordNetAugmenter(pct_words_to_swap=0.2, transformations_per_example=3)

    def get_nli(self, premise, hypothesis):
        inputs = self.tokenizer(premise, hypothesis, return_tensors="pt", truncation=True)
        with torch.no_grad():
            logits = self.model(**inputs).logits
            return torch.argmax(logits).item() # 0: Contr, 1: Entail, 2: Neut