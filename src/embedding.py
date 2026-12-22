from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Sample sentences
sentences = [
    "Machine Learning is a branch of Artificial Intelligence.",
    "AI allows computers to perform intelligent tasks.",
    "I love eating pizza."
]

# Convert sentences into embeddings
embeddings = model.encode(sentences)

# Display results
for i, embedding in enumerate(embeddings):
    print(f"\nSentence {i + 1}: {sentences[i]}")
    print("Embedding:", embedding)
    print("Vector dimensions:", len(embedding))