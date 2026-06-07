import re

livre_pattern = re.compile(r'^(LIVRE\s+.+)')
titre_pattern = re.compile(r'^(TITRE\s+.+)')
chapter_pattern = re.compile(r'^(CHAPITRE\s+.+)')
section_pattern = re.compile(r'^(SECTION\s+.+)')
article_pattern = re.compile(r'^Article\b.*')
STOP_SIGNAL = re.compile(r'^CODE DE PROCEDURE CIVILE', re.IGNORECASE)

def chunk_by_article(pages):
    chunks = []
    chunk_id = 0
    last_header = None

    current_livre = None
    current_titre = None
    current_chapter = None
    current_section = None
    current_article = None
    article_livre = None
    article_titre = None
    article_chapter = None
    article_section = None
    current_text = []
    current_page = None

    for page in pages:
        lines = page["text"].splitlines()
        stop = False

        for line in lines:
            line = line.strip()
            if not line:
                continue

            if STOP_SIGNAL.match(line):
                stop = True
                break

            if livre_pattern.match(line):
                current_livre = line
                current_titre = None
                current_chapter = None
                current_section = None
                last_header = "livre"

            elif titre_pattern.match(line):
                current_titre = line
                current_chapter = None
                current_section = None
                last_header = "titre"

            elif chapter_pattern.match(line):
                current_chapter = line
                current_section = None
                last_header = "chapter"

            elif section_pattern.match(line):
                current_section = line
                last_header = "section"

            elif line.isupper() and last_header and not article_pattern.match(line):
                if last_header == "livre":
                    current_livre += " " + line
                elif last_header == "titre":
                    current_titre += " " + line
                elif last_header == "chapter":
                    current_chapter += " " + line
                elif last_header == "section":
                    current_section += " " + line

            elif article_pattern.match(line):
                if current_article and current_text:
                    chunks.append({
                        "chunk_id": chunk_id,
                        "page": current_page,
                        "livre": article_livre,
                        "titre": article_titre,
                        "chapter": article_chapter,
                        "section": article_section,
                        "article": current_article,
                        "text": " ".join(current_text).strip()
                    })
                    chunk_id += 1

                current_article = line
                current_page = page["page"]
                current_text = []
                article_livre = current_livre
                article_titre = current_titre
                article_chapter = current_chapter
                article_section = current_section
                last_header = None

            else:
                if current_article:
                    current_text.append(line)

        if stop:
            break

    if current_article and current_text:
        chunks.append({
            "chunk_id": chunk_id,
            "page": current_page,
            "livre": article_livre,
            "titre": article_titre,
            "chapter": article_chapter,
            "section": article_section,
            "article": current_article,
            "text": " ".join(current_text).strip()
        })

    return chunks