from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 1. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 2. Our sample documents
sentences = [
    "Machine Learning is a branch of Artificial Intelligence.",
    "Artificial Intelligence allows machines to learn.",
    "I love eating pizza."
]

# 3. Convert sentences into embeddings
embeddings = model.encode(
    sentences,
    convert_to_numpy=True,
    normalize_embeddings=True
)

# 4. Create a FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

# 5. Store embeddings in FAISS
index.add(embeddings.astype("float32"))

# 6. Search using a question
query = "Explain Machine Learning"

query_embedding = model.encode(
    [query],
    convert_to_numpy=True,
    normalize_embeddings=True
)

# 7. Find the two most similar sentences
scores, results = index.search(
    query_embedding.astype("float32"),
    k=2
)

# 8. Display search results
print("\nSearch Query:", query)
print("\nMost Relevant Results:\n")

for i, result_index in enumerate(results[0]):
    print(f"Result {i + 1}: {sentences[result_index]}")
    print(f"Similarity Score: {scores[0][i]:.4f}\n")