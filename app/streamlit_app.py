import streamlit as st

from app.retriever import search
from app.llm import generate_answer


# Page configuration
st.set_page_config(
    page_title="PDF Question Answering",
    page_icon="📚",
    layout="wide"
)


# Title
st.title("📚 PDF Question Answering System")

st.write(
    "Ask questions about the uploaded PDF using RAG."
)


# Question input
question = st.text_input(
    "Ask a question:",
    placeholder="What is a real-time operating system?"
)


# Ask button
if st.button("Ask"):

    if not question.strip():
        st.warning("Please enter a question.")

    else:
        with st.spinner("Searching the PDF..."):

            # Retrieve relevant chunks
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

        with st.spinner("Generating answer..."):

            # Generate answer using Gemini
            answer = generate_answer(
                question,
                context
            )

        # Display answer
        st.subheader("Answer")

        st.write(answer)

        # Display sources
        st.subheader("Sources")

        pages = sorted(
            set(result["page"] for result in results)
        )

        for page in pages:
            st.write(f"📄 Page {page}")