import logging
from models import load_model
from analyze_logic import analyze_logic
from constants import model_name
from typing import List
from serviceModels import * 



tokenizer, model = load_model(model_name)
# logging.basicConfig(level=logging.INFO, format='%s(asctime)s - %(levelname)s - %(message)s')
logging.basicConfig(level=logging.INFO)


def loophole_finder(policy_clauses: List[str]):
    print("--- 🔍 Starting Loophole Scan ---")
    ambiguities = []
    contradictions = []
    for i, clause_a in enumerate(policy_clauses):
        for j, clause_b in enumerate(policy_clauses):
            if i >= j: continue # Avoid comparing same clauses twice
            
            result, score = analyze_logic( model,tokenizer,clause_a, clause_b)
            
            if result == "CONTRADICTION":
                print(f"⚠️ LOOPHOLE DETECTED (Conflicting Rules):")
                print(f"   Rule A: {clause_a}")
                print(f"   Rule B: {clause_b}")
                print(f"   Confidence: {score:.2%}\n")
                contradictions.append(AnalysisResult(
                    clause_a=PolicyClause(clause_text=clause_a),
                    clause_b=PolicyClause(clause_text=clause_b),
                    relationship=result,
                    confidence=score
                ))
                

            elif result == "NEUTRAL":
                print(f"❓ AMBIGUITY FOUND (Potential Loophole):")
                print(f"   '{clause_b}' is not clearly governed by '{clause_a}'\n")
                ambiguities.append(AnalysisResult(
                    clause_a=PolicyClause(clause_text=clause_a),
                    clause_b=PolicyClause(clause_text=clause_b),
                    relationship=result,
                    confidence=score
                ))
            
            


    print("--- ✅ Loophole Scan Complete ---")


    return LoopholeReport(
        detected_loopholes=contradictions,
        ambiguities=ambiguities,
        summary=f"Scan complete. Detected {len(contradictions)} loopholes and {len(ambiguities)} ambiguities."
    )