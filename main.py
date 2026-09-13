import os

from app.ingestion import extract_text
from app.chunking import create_chunks
from app.vectorstore import create_vectorstore
from app.retriever import search
from app.llm import generate_answer


PDF_PATH = "data/pdfs/operating_system.pdf"


# -----------------------------
# Create vector database
# -----------------------------

if not os.path.exists(
    "vectorstore/index.faiss"
):

    print("Reading PDF...")

    pages = extract_text(
        PDF_PATH
    )

    print(
        f"Total pages: {len(pages)}"
    )

    print("Creating chunks...")

    chunks = create_chunks(
        pages
    )

    print(
        f"Total chunks: {len(chunks)}"
    )

    print("Creating embeddings...")

    create_vectorstore(
        chunks
    )


# -----------------------------
# Question answering
# -----------------------------

question = input(
    "\nAsk a question: "
)


print(
    "\nSearching PDF..."
)

results = search(
    question,
    top_k=3
)


# Create context
context = ""

for result in results:

    context += f"""
Page {result['page']}:

{result['text']}

"""


print(
    "Generating answer..."
)

answer = generate_answer(
    question,
    context
)


print(
    "\n========== ANSWER =========="
)

print(answer)


print(
    "\n========== SOURCES =========="
)

for result in results:

    print(
        f"Page {result['page']}"
    )