import pickle
import faiss

from app.embeddings import load_embedding_model


# Load vector database
index = faiss.read_index("vectorstore/index.faiss")

# Load chunks
with open("vectorstore/chunks.pkl", "rb") as file:
    chunks = pickle.load(file)

# Load embedding model only once
print("Loading embedding model...")
model = load_embedding_model()


def search(query, top_k=3):

    # Convert question into embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    # Search FAISS
    distances, indices = index.search(
        query_embedding,
        top_k
    )

    results = []

    for distance, index_position in zip(
        distances[0],
        indices[0]
    ):
        results.append({
            "text": chunks[index_position]["text"],
            "page": chunks[index_position]["page"],
            "distance": float(distance)
        })

    return results