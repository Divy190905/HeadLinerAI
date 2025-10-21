import fitz  # PyMuPDF
from .logging_setup import get_logger
from .config import CONFIG

logger = get_logger(__name__)

def detect_pdf_format(pdf_path: str):
    doc = fitz.open(pdf_path)
    total_text = 0
    total_area = 0

    for page in doc:
        text = page.get_text("text")
        total_text += len(text.strip())
        total_area += 1

    avg_text_per_page = total_text / max(total_area, 1)
    logger.info(f"Average text length per page: {avg_text_per_page:.2f}")

    # Heuristic: if average text length is low, assume image-based PDF
    if avg_text_per_page < CONFIG["min_text_length"]:
        logger.info("Detected: Image-based PDF (needs OCR)")
        return "image"
    else:
        logger.info("Detected: Selectable-text PDF")
        return "text"
