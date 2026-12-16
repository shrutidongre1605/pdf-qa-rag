
from pathlib import Path
import hashlib

from app.ingestion import extract_text
from app.chunking import create_chunks
from app.vectorstore import (
    create_vectorstore,
    get_indexed_hashes
)


PDF_DIRECTORY = Path("data/pdfs")


def calculate_file_hash(pdf_path):

    sha256 = hashlib.sha256()

    with open(pdf_path, "rb") as file:

        for block in iter(
            lambda: file.read(1024 * 1024),
            b""
        ):
            sha256.update(block)

    return sha256.hexdigest()


def process_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    print(f"\nProcessing: {pdf_path.name}")

    try:

        file_hash = calculate_file_hash(pdf_path)

        if file_hash in get_indexed_hashes():

            print("Document already indexed. Skipping.")

            return False

        pages = extract_text(pdf_path)

        chunks = create_chunks(pages)

        for chunk in chunks:
            chunk["source_hash"] = file_hash

        print(f"Pages extracted: {len(pages)}")
        print(f"Chunks created: {len(chunks)}")

        create_vectorstore(chunks)

        print(f"Successfully indexed: {pdf_path.name}")

        return True

    except Exception as error:

        print(f"Error processing {pdf_path.name}: {error}")

        return False


def process_pdfs():

    PDF_DIRECTORY.mkdir(
        parents=True,
        exist_ok=True
    )

    pdf_files = list(
        PDF_DIRECTORY.glob("*.pdf")
    )

    if not pdf_files:
        print("No PDF files found.")
        return

    successful = 0

    for pdf_path in pdf_files:

        if process_pdf(pdf_path):
            successful += 1

    print("\nIndexing completed.")

    print(f"New documents indexed: {successful}")


if __name__ == "__main__":
    process_pdfs()
