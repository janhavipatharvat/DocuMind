from src.rag_pipeline import create_vector_database
from src.embedding import model

PDF_PATH = "data/uploaded_documents/think_python.pdf"

questions = [
    "What does the Python len() function return when used on a string?",
    "What is a counter in programming, as described in the book?"
]

print("Building vector database...")
index, chunks = create_vector_database(PDF_PATH)

for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    query_embedding = model.encode(
        [question],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores, results = index.search(
        query_embedding.astype("float32"),
        k=10
    )

    for rank, chunk_index in enumerate(results[0], start=1):

        if chunk_index < 0:
            continue

        chunk = chunks[chunk_index]

        print(f"\nRank: {rank}")
        print(f"Page: {chunk['page']}")
        print(f"Similarity: {scores[0][rank - 1]:.4f}")
        print(f"Text: {chunk['text'][:350]}")
