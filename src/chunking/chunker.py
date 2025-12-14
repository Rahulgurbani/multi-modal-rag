from typing import List, Dict

def chunk_text(text: str, max_chars=1000, overlap=200):
    chunks = []
    start = 0

    while start < len(text):
        end = start + max_chars
        chunk = text[start:end]
        chunks.append(chunk)
        start = end - overlap

    return chunks


def smart_chunk(blocks: List[Dict]) -> List[Dict]:
    chunked_data = []

    for block in blocks:
        block_type = block["type"]
        page = block["page"]
        content = block["content"]

        # Tables: keep as-is
        if block_type == "table":
            chunked_data.append({
                "type": "table",
                "page": page,
                "content": str(content)
            })

        # Text & OCR: split into smaller chunks
        else:
            text_chunks = chunk_text(content)
            for chunk in text_chunks:
                chunked_data.append({
                    "type": block_type,
                    "page": page,
                    "content": chunk
                })

    return chunked_data
