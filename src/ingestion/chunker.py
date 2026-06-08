import re

STRUCTURAL = re.compile(r'^(LIVRE|TITRE|CHAPITRE|SECTION|Article)\b')
livre_pattern = re.compile(r'^(LIVRE\s+.+)')
titre_pattern = re.compile(r'^(TITRE\s+.+)')
chapter_pattern = re.compile(r'^(CHAPITRE\s+.+)')
section_pattern = re.compile(r'^(SECTION\s+.+)')
article_pattern = re.compile(r'^Article\b.*')
all_caps_line = re.compile(r'^[A-ZÀÂÇÉÈÊËÎÏÔÙÛÜŸŒÆ\s\(\)\'\-\/\,\.]+$')
STOP_SIGNAL = re.compile(r'^CODE DE PROCEDURE CIVILE', re.IGNORECASE)


def merge_split_headers(pages):
    for page in pages:
        lines = page["text"].splitlines()
        merged = []
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if STRUCTURAL.match(line) and not article_pattern.match(line):
                while i + 1 < len(lines):
                    next_line = lines[i + 1].strip()
                    if (
                        next_line
                        and all_caps_line.match(next_line)
                        and not STRUCTURAL.match(next_line)
                    ):
                        line = line + " " + next_line
                        i += 1
                    else:
                        break
            merged.append(line)
            i += 1
        page["text"] = "\n".join(merged)
    return pages


def chunk_by_article(pages):
    # Run merge first to ensure headers are clean before chunking
    pages = merge_split_headers(pages)

    chunks = []
    chunk_id = 0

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

            elif titre_pattern.match(line):
                current_titre = line
                current_chapter = None
                current_section = None

            elif chapter_pattern.match(line):
                current_chapter = line
                current_section = None

            elif section_pattern.match(line):
                current_section = line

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