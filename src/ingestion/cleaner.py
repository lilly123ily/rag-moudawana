import re

def is_doubled_char_pattern(line):
    s = re.sub(r'\s+', '', line)

    if len(s) % 2 != 0:
        return False

    return all(s[i] == s[i+1] for i in range(0, len(s), 2))


def clean_text(text):

    # 1. remove PURL links
    text = re.sub(r'PURL:\s*https?://\S+', '', text)

    # 2. remove page numbers like -2 -, -14 -
    text = re.sub(r'\n\s*-\d+\s*-\s*\n', '\n', text)

    # 3. normalize spaces (NOT removing newlines yet)
    text = re.sub(r'[ \t]+', ' ', text)

    # 4. now process line-by-line OCR fixes
    lines = text.splitlines()
    cleaned_lines = []

    for line in lines:

        # fix fully duplicated OCR lines
        if line.isupper() and is_doubled_char_pattern(line):
            line = re.sub(r'(.)\1', r'\1', line)

        cleaned_lines.append(line)

    # 5. finally re-join clean text
    return "\n".join(cleaned_lines)



def clean_pages(pages):
    for page in pages:
        page["text"] = clean_text(page["text"])
    return pages 



def merge_split_headers(pages):
    header_start = re.compile(r'^(LIVRE|TITRE|CHAPITRE|SECTION)\s+.+')
    new_header = re.compile(r'^(LIVRE|TITRE|CHAPITRE|SECTION)\s+')
    all_caps_line = re.compile(r'^[A-ZÀÂÇÉÈÊËÎÏÔÙÛÜŸŒÆ\s\(\)\'\-\/\,\.]+$')
    
    for page in pages:
        lines = page["text"].splitlines()
        merged = []
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            if header_start.match(line):
                while i + 1 < len(lines):
                    next_line = lines[i + 1].strip()
                    if all_caps_line.match(next_line) and not new_header.match(next_line):
                        line = line + " " + next_line
                        i += 1
                    else:
                        break
            merged.append(line)
            i += 1
        page["text"] = "\n".join(merged)
    
    return pages


