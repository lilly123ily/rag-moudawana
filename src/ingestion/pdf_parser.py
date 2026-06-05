import pdfplumber

def extract_text_from_pdf(pdf_path):
    pages = []

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start = 1):
            text = page.extract_text()

            if text:
                pages.append(
                    {
                        "page": page_num,
                        "text": text.strip()
                    }
                )

    return pages