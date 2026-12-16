
from pathlib import Path
import pymupdf


def extract_text(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF not found: {pdf_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    pages = []

    try:
        with pymupdf.open(pdf_path) as document:

            if document.page_count == 0:
                raise ValueError("PDF contains no pages.")

            for page_number, page in enumerate(document):

                text = page.get_text("text").strip()

                if text:
                    pages.append({
                        "page": page_number + 1,
                        "source": pdf_path.name,
                        "text": text
                    })

    except Exception as error:
        raise ValueError(
            f"Could not read {pdf_path.name}: {error}"
        ) from error

    if not pages:
        raise ValueError(
            f"No extractable text found in {pdf_path.name}"
        )

    return pages
