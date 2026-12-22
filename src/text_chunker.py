def split_text(pages, chunk_size=500, overlap=100):

    chunks = []

    for page in pages:

        text = page["text"]
        page_number = page["page"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk = text[start:end]

            chunks.append({
                "page": page_number,
                "text": chunk
            })

            start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    sample_pages = [
        {
            "page": 1,
            "text": "Machine Learning is a branch of Artificial Intelligence. "
                    "It allows computers to learn from data."
        },
        {
            "page": 2,
            "text": "Deep Learning is a subset of Machine Learning. "
                    "NLP helps computers understand human language."
        }
    ]

    chunks = split_text(sample_pages, chunk_size=50, overlap=10)

    for i, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {i}")
        print(f"Page: {chunk['page']}")
        print(f"Text: {chunk['text']}")