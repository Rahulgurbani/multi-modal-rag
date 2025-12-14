from .text import extract_text
from .tables import extract_tables
from .images import extract_images
from .ocr import ocr_images

def ingest_document(pdf_path):
    text = extract_text(pdf_path)
    tables = extract_tables(pdf_path)
    images = extract_images(pdf_path)
    ocr_text = ocr_images(images)

    return text + tables + ocr_text
