
from pathlib import Path
import os
import pickle

import faiss

from app.embeddings import (
    load_embedding_model,
    create_embeddings
)


VECTORSTORE_DIR = Path("vectorstore")

INDEX_PATH = VECTORSTORE_DIR / "index.faiss"
CHUNKS_PATH = VECTORSTORE_DIR / "chunks.pkl"


def load_vectorstore():

    if not INDEX_PATH.exists() or not CHUNKS_PATH.exists():
        return None, []

    index = faiss.read_index(str(INDEX_PATH))

    with open(CHUNKS_PATH, "rb") as file:
        chunks = pickle.load(file)

    if index.ntotal != len(chunks):
        raise ValueError(
            "FAISS index and chunk metadata are inconsistent."
        )

    return index, chunks


def get_indexed_hashes():

    _, chunks = load_vectorstore()

    return {
        chunk["source_hash"]
        for chunk in chunks
        if chunk.get("source_hash")
    }


def create_vectorstore(chunks):

    if not chunks:
        raise ValueError("No chunks to index.")

    VECTORSTORE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    existing_index, existing_chunks = load_vectorstore()

    existing_hashes = get_indexed_hashes()

    incoming_hashes = {
        chunk.get("source_hash")
        for chunk in chunks
        if chunk.get("source_hash")
    }

    if existing_hashes.intersection(incoming_hashes):
        raise ValueError("Document already indexed.")

    model = load_embedding_model()

    embeddings = create_embeddings(
        chunks,
        model
    )

    embeddings = embeddings.astype("float32")

    if existing_index is None:

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatL2(dimension)

    else:

        index = existing_index

        if index.d != embeddings.shape[1]:
            raise ValueError(
                "Embedding dimension mismatch."
            )

    index.add(embeddings)

    all_chunks = existing_chunks + chunks

    index_temp = VECTORSTORE_DIR / "index.tmp"
    chunks_temp = VECTORSTORE_DIR / "chunks.tmp"

    try:

        faiss.write_index(
            index,
            str(index_temp)
        )

        with open(chunks_temp, "wb") as file:
            pickle.dump(all_chunks, file)

        os.replace(index_temp, INDEX_PATH)
        os.replace(chunks_temp, CHUNKS_PATH)

    finally:

        if index_temp.exists():
            index_temp.unlink()

        if chunks_temp.exists():
            chunks_temp.unlink()

    print(
        f"Successfully indexed {len(chunks)} chunks."
    )

    print(
        f"Total vectors: {index.ntotal}"
    )

    return index
