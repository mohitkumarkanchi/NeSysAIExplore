from pydantic import BaseModel



class OmniXModelConfig(BaseModel):
    model_name: str = "facebook/bart-large-mnli"
    device: str = "cuda"  # or "cpu"
    threshold: float = 0.9  # Confidence threshold for logical relationship classification


class PolicyClause(BaseModel):
    clause_text: str



class AnalysisResult(BaseModel):
    clause_a: PolicyClause
    clause_b: PolicyClause
    relationship: str  # "ENTAILMENT", "CONTRADICTION", "NEUTRAL"
    confidence: float


class LoopholeReport(BaseModel):
    detected_loopholes: list[AnalysisResult]
    ambiguities: list[AnalysisResult]
    summary: str

class ServiceInfo(BaseModel):
    name: str
    version: str
    description: str

class OminXServiceConfig(BaseModel):
    service_info: ServiceInfo = ServiceInfo(
        name="OminX Service",
        version="1.0.0",
        description="A service for analyzing policy loopholes using neuro-symbolic AI."
    )

class AnalyzePolicyRequest(BaseModel):
    policy_clauses: list[PolicyClause]

class AnalyzePolicyResponse(BaseModel):
    report: LoopholeReport
    