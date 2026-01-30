
import torch 
from typing import Tuple
from serviceModels import *




def analyze_logic(model,tokenizer,premise:str, hypothesis:str) -> Tuple[str, float]:
    """Analyzes the logical relationship between two clauses using a neural network model."""
    # Prepare the input for the neural network
    features = tokenizer(premise, hypothesis,  padding=True, truncation=True, return_tensors="pt")
    
    model.eval()
    with torch.no_grad():
        scores = model(**features).logits
        # Label mapping: 0: contradiction, 1: entailment, 2: neutral
        label_id = torch.argmax(scores).item()
        prediction = ["CONTRADICTION", "ENTAILMENT", "NEUTRAL"][label_id]
        confidence = torch.softmax(scores, dim=1)[0][label_id].item()

    return prediction, confidence