import spacy
from typing import List
from pathlib import Path
import pypdf

# 1. Load NLP models
nlp = spacy.load("en_core_web_sm")

def extract_clauses_from_pdf(pdf_path: Path) -> List[str]:
    """Extracts and cleans text clauses from a PDF file."""
    with open(pdf_path, "rb") as f:
        doc = pypdf.PdfReader(f)
    
        full_text = ""
        for page in doc.pages:
            full_text += page.extract_text() + "\n"
    
    # Use Spacy to split text into clean sentences/clauses
    doc_spacy = nlp(full_text)
    # Filter out very short strings (like page numbers or headers)
    clauses = [sent.text.strip() for sent in doc_spacy.sents if len(sent.text) > 20]
    return clauses