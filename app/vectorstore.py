import os
import pickle

import faiss

from app.embeddings import (
    load_embedding_model,
    create_embeddings
)


def create_vectorstore(chunks):

    # Load embedding model
    model = load_embedding_model()

    # Create embeddings
    embeddings = create_embeddings(
        chunks,
        model
    )

    # Get vector dimension
    dimension = embeddings.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(
        dimension
    )

    # Add embeddings
    index.add(embeddings)

    # Create directory
    os.makedirs(
        "vectorstore",
        exist_ok=True
    )

    # Save FAISS index
    faiss.write_index(
        index,
        "vectorstore/index.faiss"
    )

    # Save chunks
    with open(
        "vectorstore/chunks.pkl",
        "wb"
    ) as file:

        pickle.dump(
            chunks,
            file
        )

    print(
        "Vector database created successfully!"
    )

    return index