import pytesseract
from PIL import Image

def ocr_images(images):
    ocr_results = []

    for img in images:
        try:
            text = pytesseract.image_to_string(Image.open(img["path"]))
            if text.strip():
                ocr_results.append({
                    "type": "ocr",
                    "page": img["page"],
                    "content": text
                })
        except Exception:
            pass

    return ocr_results
