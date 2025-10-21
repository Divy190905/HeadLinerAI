import io
from pathlib import Path
from pdf2image import convert_from_path
from PIL import Image
import pytesseract
from tqdm import tqdm
from .logging_setup import get_logger
from .config import CONFIG

logger = get_logger(__name__)

def extract_ocr_text(pdf_path: str):
    """
    Convert each PDF page to an image and run OCR via Tesseract.
    Returns a list of extracted text per page.
    """
    dpi = CONFIG["dpi"]
    logger.info(f"Converting PDF pages to images at {dpi} DPI...")
    pages = convert_from_path(pdf_path, dpi=dpi)

    extracted = []
    for i, page_img in enumerate(tqdm(pages, desc="Running OCR")):
        # Convert to grayscale (optional, helps OCR)
        gray = page_img.convert("L")

        # OCR options: English, automatic page segmentation
        ocr_text = pytesseract.image_to_string(gray, lang="eng", config="--psm 3")
        ocr_text = ocr_text.strip()

        logger.info(f"Page {i+1}: {len(ocr_text)} characters extracted by OCR.")
        extracted.append(ocr_text)

    return extracted
