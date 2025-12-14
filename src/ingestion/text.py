import fitz  # PyMuPDF

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text_blocks = []

    for page_num, page in enumerate(doc, start=1):
        text = page.get_text()
        if text.strip():
            text_blocks.append({
                "type": "text",
                "page": page_num,
                "content": text
            })

    return text_blocks
