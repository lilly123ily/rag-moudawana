import json
import os
from pdf_parser import extract_text_from_pdf
from cleaner import clean_pages
from chunker import chunk_by_article, merge_split_headers

RAW_PDF = "data/raw/Codefamille_06.pdf"
OUTPUT_PATH = "data/processed/chunks.json"

def run():
    os.makedirs("data/processed", exist_ok=True)

    print("Parsing PDF...")
    pages = extract_text_from_pdf(RAW_PDF)

    print("Cleaning...")
    pages = clean_pages(pages)
    pages = merge_split_headers(pages)

    print("Chunking...")
    chunks = chunk_by_article(pages)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

    print(f"Done: {len(chunks)} chunks saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    run()