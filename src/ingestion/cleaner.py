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






