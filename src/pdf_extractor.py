from pypdf import PdfReader

def extract_text(pdf_path):

    reader = PdfReader(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text and text.strip():

            extracted_pages.append({
                "page": page_number,
                "text": text.strip()
            })

    return extracted_pages


if __name__ == "__main__":

    pdf_path = "data/uploaded_documents/think_python.pdf"

    pages = extract_text(pdf_path)

    print("PDF Text Extraction Successful!")

    for page in pages[:3]:

        print(f"\nPage Number: {page['page']}")
        print(page["text"][:500])