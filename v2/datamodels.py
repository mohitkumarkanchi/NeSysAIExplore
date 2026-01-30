from pydantic import BaseModel
from typing import List, Optional

class AuditResult(BaseModel):
    rule_id: str
    text: str
    conflicts: List[str]
    unregulated_entities: List[str]

class AdversarialReport(BaseModel):
    original_rule: str
    adversarial_variants: List[str]
    status: str # e.g., "Potential Loophole Found"