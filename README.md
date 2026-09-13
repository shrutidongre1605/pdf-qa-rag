# 📚 PDF Question Answering System

A **PDF Question Answering System** built using **Retrieval-Augmented Generation (RAG)**. The application extracts information from PDF documents, converts the content into vector embeddings, retrieves relevant sections using FAISS, and uses Google's Gemini model to generate accurate answers.

## 🚀 Features

* 📄 Extract text from PDF documents
* ✂️ Split documents into smaller chunks
* 🧠 Generate embeddings using Sentence Transformers
* 🔎 Semantic search using FAISS
* 🤖 Generate answers using Gemini
* 📑 Display source page numbers
* 🌐 Streamlit web interface
* 🔐 API key stored securely using environment variables

## 🏗️ Architecture

```text
PDF
 ↓
PyMuPDF
 ↓
Text Extraction
 ↓
Chunking
 ↓
Sentence Transformers
 ↓
Embeddings
 ↓
FAISS Vector Database
 ↓
Question
 ↓
Question Embedding
 ↓
Similarity Search
 ↓
Relevant Chunks
 ↓
Gemini
 ↓
Answer + Source Pages
```

## 📁 Project Structure

```text
pdf-qa-rag/
│
├── app/
│   ├── __init__.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── prompts.py
│   ├── llm.py
│   └── streamlit_app.py
│
├── data/
│   └── pdfs/
│
├── vectorstore/
│
├── .env
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## 🛠️ Technologies Used

* **Python**
* **PyMuPDF**
* **LangChain Text Splitters**
* **Sentence Transformers**
* **FAISS**
* **Google Gemini API**
* **Streamlit**
* **python-dotenv**

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/pdf-qa-rag.git
cd pdf-qa-rag
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 API Key Setup

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit your `.env` file or API key to GitHub.

## ▶️ Running the Application

Run the Streamlit application:

```bash
python -m streamlit run app/streamlit_app.py
```

The application will open in your browser.

## 💡 Example Questions

You can ask questions such as:

```text
What is an operating system?

What is a real-time operating system?

What are the functions of an operating system?

What is process scheduling?
```

The system retrieves relevant information from the PDF and generates an answer using the retrieved context.

## 🔍 RAG Pipeline

The application follows these main stages:

### 1. Document Ingestion

PDF text is extracted using PyMuPDF.

### 2. Chunking

The extracted text is divided into smaller overlapping chunks.

### 3. Embeddings

Each chunk is converted into a numerical vector using the Sentence Transformer model:

```text
all-MiniLM-L6-v2
```

### 4. Vector Storage

The embeddings are stored in a FAISS index for efficient similarity search.

### 5. Retrieval

When a user asks a question, the question is converted into an embedding and compared with the stored vectors.

### 6. Generation

The most relevant chunks are passed to Gemini, which generates the final answer.

## 🔐 Security

The following files and directories should not be committed:

```text
.env
venv/
vectorstore/
data/pdfs/
__pycache__/
```

These are included in `.gitignore`.

## 🚧 Future Improvements

* [ ] Upload PDFs directly through Streamlit
* [ ] Support multiple PDFs
* [ ] Add chat history
* [ ] Improve retrieval accuracy
* [ ] Add document metadata filtering
* [ ] Add reranking
* [ ] Display retrieved text alongside answers
* [ ] Add PDF page preview
* [ ] Deploy the application online

## 👨‍💻 Author

Built as a learning and portfolio project to understand **Retrieval-Augmented Generation (RAG)**, vector databases, embeddings, LLMs, and Streamlit.
