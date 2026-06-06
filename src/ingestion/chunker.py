import re

chapter_pattern = re.compile(r'^(CHAPITRE\s+.+|SECTION\s+.+|TITRE\s+.+|LIVRE\s+.+|CODE\s+.+|ORGANISATION\s+.+)', re.IGNORECASE)
article_pattern = re.compile(r'^(Article\s+\w+)', re.IGNORECASE)

def chunk_by_article(pages):
    chunks = []
    chunk_id = 0
    current_chapter = None
    current_article = None
    current_text = []
    current_page = None

    for page in pages:
        lines = page["text"].splitlines()

        for line in lines:
            line = line.strip()

            if chapter_pattern.match(line):
                current_chapter= line

            elif article_pattern.match(line):
                if current_article and current_text:
                    chunks.append(
                        {
                            "chunk_id": chunk_id,
                            "page": current_page,
                            "chapter": current_chapter,
                            "article": current_article,
                            "text": " ".join(current_text).strip()
                        }
                    )
                    chunk_id += 1
                
                current_article = line
                current_page = page["page"]
                current_text = []
            
            else:
                if current_article: 
                    current_text.append(line)

    if current_article and current_text:
        chunks.append(
            {
                "chunk_id": chunk_id,
                "page": current_page,
                "article": current_article,
                "text": " ".join(current_text).strip()
            }
        )
    return chunks