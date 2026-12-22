# DocuMind 📚

**AI-Powered Document Question Answering System using Retrieval-Augmented Generation (RAG)**

DocuMind is a Python-based application that allows users to ask questions about PDF documents and receive AI-generated answers based on the document's content.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from documents before passing the context to a locally running Large Language Model (LLM).

## 🚀 Features

- **PDF Text Extraction:** Extracts text from PDF documents using PyPDF.
- **Text Chunking:** Splits extracted content into smaller, overlapping chunks.
- **Semantic Embeddings:** Converts text into numerical vectors using Sentence Transformers.
- **Vector Search:** Uses FAISS to retrieve relevant document sections.
- **Local LLM Integration:** Generates answers using Qwen 2.5 (3B) through Ollama.
- **Page-Level References:** Displays the document page numbers associated with retrieved information.
- **Context-Grounded Answers:** Designed to answer using retrieved document content and indicate when information is unavailable.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embeddings |
| FAISS | Vector similarity search |
| NumPy | Numerical operations |
| Ollama | Local LLM execution |
| Qwen 2.5 (3B) | Answer generation |

## 🏗️ Project Architecture

DocuMind follows a Retrieval-Augmented Generation workflow:

1. **Document Input:** A user provides a PDF document.
2. **Text Extraction:** Text is extracted from the PDF while preserving page numbers.
3. **Text Chunking:** Extracted text is divided into smaller chunks with overlapping content.
4. **Embedding Generation:** Sentence Transformers converts chunks into vector embeddings.
5. **Vector Storage:** FAISS stores the embeddings for similarity-based retrieval.
6. **Question Processing:** The user's question is converted into an embedding.
7. **Context Retrieval:** FAISS retrieves the most relevant document chunks.
8. **Answer Generation:** Retrieved context is passed to Qwen 2.5 through Ollama to generate an answer.

## 📂 Project Structure

```text
DocuMind/
│
├── data/
│   └── uploaded_documents/
│
├── src/
│   ├── embedding.py
│   ├── faiss_search.py
│   ├── llm.py
│   ├── pdf_extractor.py
│   ├── rag_pipeline.py
│   └── text_chunker.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.13
- Git
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/janhavipatharvat/DocuMind.git
cd DocuMind
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Ollama

Install Ollama and download the Qwen 2.5 model:

```bash
ollama pull qwen2.5:3b
```

Make sure the Ollama service is running.

### 5. Add a PDF Document

Place your PDF inside:

```text
data/uploaded_documents/
```

### 6. Run DocuMind

From the project root directory, execute:

```bash
python -m src.rag_pipeline
```

Start asking questions about your document!

Type `exit` to stop the application.

## 🔮 Future Improvements

- Interactive user interface using Streamlit.
- Support for additional document formats.
- Improved retrieval accuracy and relevance.
- Comprehensive RAG evaluation using a question-answer test dataset.
- Better source attribution and answer verification.
- OCR support for scanned PDF documents.

## ⚠️ Current Limitations

- Currently supports text-based PDF extraction.
- Scanned PDFs requiring OCR are not supported yet.
- Retrieval uses basic FAISS similarity search.
- Answer quality depends on the relevance of retrieved document chunks.
- The application currently runs locally through the command line.

## 👩‍💻 Author

**Janhavi Patharvat**

- GitHub: [janhavipatharvat](https://github.com/janhavipatharvat)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/janhavi-patharvat-36a5b0374/)

---

⭐ If you find this project interesting, consider giving it a star!