from src.pdf_extractor import extract_text
from src.text_chunker import split_text
from src.embedding import model
from src.llm import generate_answer

import faiss
import numpy as np


def create_vector_database(pdf_path):

    # 1. Extract text with page numbers
    pages = extract_text(pdf_path)

    if not pages:
        raise ValueError("No text found in PDF.")

    # 2. Split pages into chunks
    chunks = split_text(pages)

    if not chunks:
        raise ValueError("No chunks created.")

    print(f"Total chunks created: {len(chunks)}")

    # 3. Extract only chunk text for embeddings
    chunk_texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        chunk_texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # 4. Create FAISS index
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings.astype("float32"))

    return index, chunks


def ask_question(index, chunks, question):

    # 5. Convert question into embedding
    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # 6. Retrieve relevant chunks
    scores, results = index.search(
        query_embedding.astype("float32"),
        k=min(3, len(chunks))
    )

    # 7. Prepare retrieved context
    retrieved_chunks = []
    source_pages = set()

    print("\n--- Retrieved Context ---")

    for rank, chunk_index in enumerate(results[0]):

        if chunk_index >= 0:

            chunk = chunks[chunk_index]

            page_number = chunk["page"]
            chunk_text = chunk["text"]

            source_pages.add(page_number)

            retrieved_chunks.append(
                f"Page {page_number}:\n{chunk_text}"
            )

            print(f"\nResult {rank + 1}")
            print(f"Page Number: {page_number}")
            print(f"Similarity Score: {scores[0][rank]:.4f}")
            print(chunk_text)

    print("\n--- End of Retrieved Context ---")

    # 8. Combine retrieved text
    context = "\n\n".join(retrieved_chunks)

    # 9. Generate answer using Qwen
    answer = generate_answer(context, question)

    return answer, sorted(source_pages)


if __name__ == "__main__":

    pdf_path = "data/uploaded_documents/think_python.pdf"

    index, chunks = create_vector_database(pdf_path)

    print("\nDocuMind is ready!")

    while True:

        question = input("\nAsk a question (type exit to quit): ")

        if question.lower().strip() == "exit":
            break

        answer, sources = ask_question(index, chunks, question)

        print("\nDocuMind Answer:\n")
        print(answer)

        print("\nSources:")

        for page in sources:
            print(f"Think Python - Page {page}")