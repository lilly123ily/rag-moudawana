import json
import os
import sys 
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from config import CODE_FAMILLE, CHUNK_PATH

from pdf_parser import extract_text_from_pdf
from cleaner import clean_pages
from chunker import chunk_by_article, merge_split_headers


def run():
    os.makedirs("data/processed", exist_ok=True)

    print("Parsing PDF...")
    pages = extract_text_from_pdf(CODE_FAMILLE)

    print("Cleaning...")
    pages = clean_pages(pages)
    pages = merge_split_headers(pages)

    print("Chunking...")
    chunks = chunk_by_article(pages)

    with open(CHUNK_PATH, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

    print(f"Done: {len(chunks)} chunks saved to {CHUNK_PATH}")

if __name__ == "__main__":
    run()