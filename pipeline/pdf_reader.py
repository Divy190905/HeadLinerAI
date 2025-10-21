import fitz
from .logging_setup import get_logger

logger = get_logger(__name__)

def extract_selectable_text(pdf_path: str):
    doc = fitz.open(pdf_path)
    extracted = []
    for i, page in enumerate(doc):
        text = page.get_text("text").strip()
        logger.info(f"Page {i+1}: {len(text)} chars extracted")
        extracted.append(text)
    return extracted
