
from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(pages):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = []

    for page in pages:

        text_chunks = text_splitter.split_text(
            page["text"]
        )

        for chunk in text_chunks:

            if chunk.strip():

                chunks.append({
                    "text": chunk,
                    "page": page["page"],
                    "source": page["source"]
                })

    return chunks
