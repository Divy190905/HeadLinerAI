import argparse
from pathlib import Path
from .format_detector import detect_pdf_format
from .pdf_reader import extract_selectable_text
from .ocr_engine import extract_ocr_text
from .logging_setup import get_logger

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="Path to PDF file")
    parser.add_argument("--outdir", default="output", help="Output directory")
    args = parser.parse_args()

    # detect_pdf_format() can still run, just for logging
    pdf_type = detect_pdf_format(args.input)
    logger.info(f"Detected format: {pdf_type} (forcing OCR anyway)")

    Path(args.outdir).mkdir(parents=True, exist_ok=True)

    # Force OCR for all PDFs
    logger.info("Forcing OCR mode for all pages (ignoring PDF type detection).")
    pages = extract_ocr_text(args.input)
    out_file = Path(args.outdir) / "extracted_ocr.txt"

    # Write all pages into one file
    with open(out_file, "w", encoding="utf-8") as f:
        f.write("\n\n--- PAGE BREAK ---\n\n".join(pages))

    logger.info(f"Extraction complete. Output saved to {out_file}")

if __name__ == "__main__":
    main()
