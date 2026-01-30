from fastapi import FastAPI, UploadFile, File
from service import LogicService
from models import ModelLoader
import fitz

app = FastAPI()
loader = ModelLoader()

@app.post("/audit-pdf")
async def audit_document(file: UploadFile = File(...)):
    # 1. Read PDF
    stream = await file.read()
    doc = fitz.open(stream=stream, filetype="pdf")
    text = " ".join([page.get_text() for page in doc])
    
    # 2. Process
    service = LogicService(loader)
    clauses = [s.text.strip() for s in loader.nlp(text).sents if len(s.text) > 25]
    service.build_logic_graph(clauses)
    
    # 3. Adversarial Test on first rule as sample
    loopholes = service.run_adversarial_test(clauses[0]) if clauses else []
    
    return {
        "total_rules": len(clauses),
        "conflicts_found": len([e for e in service.G.edges(data=True) if e[2].get('label')=='CONFLICT']),
        "adversarial_loopholes": loopholes
    }