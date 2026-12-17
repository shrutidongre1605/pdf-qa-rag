import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st
import tempfile

from main import process_pdf
from app.retriever import search
from app.llm import generate_answer
from app.vectorstore import load_vectorstore

st.set_page_config(
    page_title="AI PDF Research Assistant",
    page_icon="📚",
    layout="wide"
)


st.title("📚 AI PDF Research Assistant")

st.write(
    "Upload multiple PDFs and ask questions "
    "across your research documents."
)


# --------------------------------
# PDF Upload Section
# --------------------------------

st.header("Upload Documents")

uploaded_files = st.file_uploader(
    "Choose PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)


if st.button(
    "Upload and Index Documents",
    disabled=not uploaded_files
):

    success_count = 0

    with tempfile.TemporaryDirectory() as temp_dir:

        for uploaded_file in uploaded_files:

            pdf_path = Path(temp_dir) / uploaded_file.name

            pdf_path.write_bytes(
                uploaded_file.getvalue()
            )

            with st.spinner(
                f"Processing {uploaded_file.name}..."
            ):

                if process_pdf(pdf_path):
                    success_count += 1

    st.success(
        f"Successfully indexed {success_count} new document(s)."
    )

    st.rerun()


# --------------------------------
# Indexed Documents
# --------------------------------

st.divider()

st.header("Indexed Documents")

try:

    index, chunks = load_vectorstore()

    if chunks:

        documents = sorted({
            chunk.get("source", "Unknown document")
            for chunk in chunks
        })

        st.write(
            f"Total indexed documents: {len(documents)}"
        )

        for document in documents:
            st.write(f"📄 {document}")

    else:

        st.info("No documents indexed yet.")

except Exception as error:

    st.error(f"Could not load documents: {error}")


# --------------------------------
# Question Answering
# --------------------------------

st.divider()

st.header("Ask Your Documents")

question = st.text_input(
    "Enter your question",
    placeholder="What are the main concepts discussed in these PDFs?"
)


if st.button("Ask Question"):

    if not question.strip():

        st.warning("Please enter a question.")

    else:

        try:

            with st.spinner("Searching documents..."):

                results = search(
                    question,
                    top_k=5
                )

            if not results:

                st.warning(
                    "No relevant information was found."
                )

            else:

                context = ""

                for result in results:

                    context += f"""
Document: {result.get('source', 'Unknown')}
Page: {result.get('page', 'Unknown')}

{result['text']}

--------------------
"""

                with st.spinner("Generating answer..."):

                    answer = generate_answer(
                        question,
                        context
                    )

                st.subheader("Answer")

                st.write(answer)

                st.subheader("Sources")

                seen_sources = set()

                for result in results:

                    source = (
                        result.get("source", "Unknown"),
                        result.get("page", "Unknown")
                    )

                    if source not in seen_sources:

                        st.write(
                            f"📄 {source[0]} — Page {source[1]}"
                        )

                        seen_sources.add(source)

        except Exception as error:

            st.error(
                f"Unable to generate answer: {error}"
            )
