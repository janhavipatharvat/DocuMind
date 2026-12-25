from src.pdf_extractor import extract_text
from src.text_chunker import split_text
from src.embedding import model
from src.llm import generate_answer

import faiss
import numpy as np


def create_vector_database(pdf_path, progress_callback=None):

    def update_progress(progress, message):
        if progress_callback:
            progress_callback(progress, message)

    # 1. Extract PDF text
    update_progress(10, "Extracting text from PDF...")

    pages = extract_text(pdf_path)

    if not pages:
        raise ValueError("No text found in PDF.")

    update_progress(30, f"Extracted text from {len(pages)} pages.")

    # 2. Split text into chunks
    update_progress(40, "Splitting document into chunks...")

    chunks = split_text(pages, chunk_size=800, overlap=150)

    if not chunks:
        raise ValueError("No chunks created.")

    print(f"Total chunks created: {len(chunks)}")

    update_progress(50, f"Created {len(chunks)} text chunks.")

    # 3. Generate embeddings
    update_progress(55, "Generating semantic embeddings...")

    chunk_texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        chunk_texts,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    update_progress(85, "Embeddings generated successfully.")

    # 4. Create FAISS index
    update_progress(90, "Building FAISS vector database...")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings.astype("float32"))

    update_progress(100, "Document processing completed!")

    return index, chunks


def ask_question(index, chunks, question):

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, results = index.search(
        query_embedding.astype("float32"),
        k=min(5, len(chunks))
    )

    retrieved_chunks = []
    source_pages = set()

    SIMILARITY_THRESHOLD = 0.40

    print("\n--- Retrieved Context ---")

    for rank, chunk_index in enumerate(results[0]):

        if chunk_index < 0:
            continue

        similarity_score = float(scores[0][rank])

        print(f"\nResult {rank + 1}")
        print(f"Similarity Score: {similarity_score:.4f}")

        if similarity_score < SIMILARITY_THRESHOLD:
            print("Skipped: Below similarity threshold")
            continue

        chunk = chunks[chunk_index]

        page_number = chunk["page"]
        chunk_text = chunk["text"]

        source_pages.add(page_number)

        retrieved_chunks.append(
            f"Page {page_number}:\n{chunk_text}"
        )

        print(f"Page Number: {page_number}")
        print(chunk_text)

    print("\n--- End of Retrieved Context ---")

    if not retrieved_chunks:
        return (
            "The information is not available in the document.",
            []
        )

    context = "\n\n".join(retrieved_chunks)

    answer = generate_answer(context, question)

    return answer, sorted(source_pages)