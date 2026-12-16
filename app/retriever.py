
from functools import lru_cache

import numpy as np

from app.embeddings import load_embedding_model
from app.vectorstore import load_vectorstore


@lru_cache(maxsize=1)
def get_embedding_model():
    """
    Load the embedding model once and reuse it.
    """
    return load_embedding_model()


def search(query, top_k=3):
    """
    Search the FAISS database and return relevant chunks.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    # Load database only when search is requested
    index, chunks = load_vectorstore()

    if index.ntotal == 0:
        return []

    # Avoid requesting more results than available vectors
    top_k = min(top_k, index.ntotal)

    # Load cached embedding model
    model = get_embedding_model()

    # Generate question embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True
    )

    query_embedding = np.ascontiguousarray(
        query_embedding,
        dtype=np.float32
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

        # Ignore invalid FAISS results
        if index_position < 0:
            continue

        chunk = chunks[index_position]

        results.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "source": chunk.get("source", "unknown.pdf"),
            "distance": float(distance)
        })

    return results
