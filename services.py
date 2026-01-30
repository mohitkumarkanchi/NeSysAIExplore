import main
from typing import Dict, Any
from serviceModels import *


# mohit owner 
class OminXService:
    def __init__(self):
        self.name = "OminX Service"
        self.version = "1.0.0"
        self.description = "A service for analyzing policy loopholes using neuro-symbolic AI."
    
    def analyze_policy(self, policy_clauses:list[str]) -> Any:
        return AnalyzePolicyResponse(report=main.loophole_finder(policy_clauses))
    
    def __repr__(self):
        return f"{self.name} v{self.version}: {self.description}"
    def get_info(self):
        return {
            "name": self.name,
            "version": self.version,
            "description": self.description
        }
