# 🔍 Policy Loophole Finder

An AI-powered logic engine designed to scan policy documents, terms of service, or legal contracts to identify logical contradictions and areas of ambiguity. 

By leveraging **Natural Language Inference (NLI)**, this tool identifies how different clauses within a single document interact, highlighting "fine print" traps or conflicting rules.

---

## 🚀 Overview

The system treats policy clauses as logical pairs (Premise and Hypothesis) to determine if they coexist harmoniously or create a legal "loophole."



### Logical Classifications:
| Result | Meaning | Risk Level |
| :--- | :--- | :--- |
| **CONTRADICTION** | Two rules directly oppose each other. | 🔴 High (Loophole) |
| **NEUTRAL** | One rule is not clearly governed by the other. | 🟡 Medium (Ambiguity) |
| **ENTAILMENT** | Rules are logically consistent. | 🟢 Low (Safe) |

---

## 🛠️ Installation

1. **Clone the repository** and navigate to the directory.
2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

### 🚦 Usage
To use the loophole finder, provide a list of policy clauses to the loophole_finder function:

```python
from main import loophole_finder

clauses = [
    "Refunds are guaranteed within 30 days of purchase.",
    "All sales are final and non-refundable under any circumstances."
]

report = loophole_finder(clauses)
print(report.summary)   
```

### Example Terminal Output:

⚠️ LOOPHOLE DETECTED (Conflicting Rules):
   Rule A: Refunds are guaranteed within 30 days...
   Rule B: All sales are final...
   Confidence: 99.12%





