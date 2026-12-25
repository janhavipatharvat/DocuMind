def split_text(pages, chunk_size=800, overlap=150):

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be between 0 and chunk_size")

    chunks = []

    for page in pages:

        text = page["text"]
        page_number = page["page"]

        paragraphs = text.split("\n")

        current_chunk = ""

        def save_chunk(content):
            content = content.strip()

            if content:
                chunks.append({
                    "page": page_number,
                    "text": content
                })

        for paragraph in paragraphs:

            paragraph = paragraph.strip()

            if not paragraph:
                continue

            # Handle paragraphs longer than chunk_size
            if len(paragraph) > chunk_size:

                save_chunk(current_chunk)
                current_chunk = ""

                words = paragraph.split()
                temp_chunk = ""

                for word in words:

                    candidate = (
                        temp_chunk + " " + word
                        if temp_chunk else word
                    )

                    if len(candidate) <= chunk_size:
                        temp_chunk = candidate

                    else:
                        save_chunk(temp_chunk)

                        # Preserve word-based overlap
                        previous_words = temp_chunk.split()
                        overlap_words = []
                        overlap_length = 0

                        for previous_word in reversed(previous_words):

                            additional_length = (
                                len(previous_word) +
                                (1 if overlap_words else 0)
                            )

                            if overlap_length + additional_length > overlap:
                                break

                            overlap_words.insert(0, previous_word)
                            overlap_length += additional_length

                        temp_chunk = " ".join(overlap_words)

                        if temp_chunk:
                            temp_chunk += " "

                        temp_chunk += word

                current_chunk = temp_chunk + "\n"
                continue

            # Add paragraph if it fits
            candidate = (
                current_chunk.rstrip() + "\n" + paragraph
                if current_chunk else paragraph
            )

            if len(candidate) <= chunk_size:

                current_chunk = candidate + "\n"

            else:

                save_chunk(current_chunk)

                # Preserve overlap from previous chunk
                previous_words = current_chunk.split()
                overlap_words = []
                overlap_length = 0

                for previous_word in reversed(previous_words):

                    additional_length = (
                        len(previous_word) +
                        (1 if overlap_words else 0)
                    )

                    if overlap_length + additional_length > overlap:
                        break

                    overlap_words.insert(0, previous_word)
                    overlap_length += additional_length

                overlap_text = " ".join(overlap_words)

                if overlap_text:
                    current_chunk = overlap_text + "\n" + paragraph + "\n"
                else:
                    current_chunk = paragraph + "\n"

        save_chunk(current_chunk)

    return chunks


if __name__ == "__main__":

    sample_pages = [
        {
            "page": 1,
            "text": (
                "Machine Learning is a branch of Artificial Intelligence.\n"
                "It allows computers to learn from data."
            )
        }
    ]

    chunks = split_text(
        sample_pages,
        chunk_size=50,
        overlap=10
    )

    for i, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {i}")
        print(f"Page: {chunk['page']}")
        print(f"Text: {chunk['text']}")
        print(f"Length: {len(chunk['text'])}")