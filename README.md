# 📚 DocuMind

**AI-Powered PDF Question Answering System using Retrieval-Augmented Generation (RAG)**

DocuMind is a Python-based application that allows users to upload PDF documents, ask questions about their content, and receive AI-generated answers grounded in the document.

It implements a Retrieval-Augmented Generation (RAG) pipeline using Sentence Transformers for semantic embeddings, FAISS for vector similarity search, and Groq-powered LLM integration for answer generation.

## 🚀 Features

- **PDF Upload:** Upload PDF documents through an interactive Streamlit interface.
- **Text Extraction:** Extracts text while preserving document page numbers using PyPDF.
- **Text Chunking:** Divides extracted text into smaller overlapping chunks.
- **Semantic Embeddings:** Converts text into numerical representations using Sentence Transformers.
- **Vector Search:** Uses FAISS for efficient similarity-based retrieval.
- **LLM Integration:** Generates context-grounded answers using the Groq API.
- **Source References:** Displays relevant PDF page numbers with generated answers.
- **Similarity Threshold:** Filters out irrelevant retrieved content using a configurable similarity threshold.
- **Hallucination Control:** Returns an appropriate response when the requested information is not available in the document.
- **Evaluation Harness:** Evaluates retrieval performance using a dataset of 40 questions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive application interface |
| PyPDF | PDF text extraction |
| Sentence Transformers | Semantic embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| FAISS | Vector similarity search |
| NumPy | Numerical operations |
| Groq API | LLM-powered answer generation |
| python-dotenv | Environment variable management |

## 🏗️ System Architecture

DocuMind follows a Retrieval-Augmented Generation workflow.

1. **Document Upload:** The user uploads a PDF document.
2. **Text Extraction:** Text is extracted from each PDF page while preserving page numbers.
3. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts each chunk into a vector embedding.
5. **Vector Indexing:** FAISS creates an index to support similarity-based retrieval.
6. **Question Embedding:** The user's question is converted into an embedding using the same model.
7. **Similarity Search:** FAISS retrieves the most relevant document chunks.
8. **Threshold Filtering:** Retrieved chunks below the configured similarity threshold are rejected.
9. **Answer Generation:** Relevant context is passed to the LLM to generate an answer.
10. **Source Display:** The application displays the PDF page numbers associated with the retrieved information.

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
├── evaluation/
│   ├── test_dataset.json
│   ├── run_evaluation.py
│   ├── diagnose_retrieval.py
│   ├── evaluation_results.json
│   └── README.md
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.13
- Git
- Groq API key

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

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add the following:

```env
GROQ_API_KEY=your_groq_api_key
LLM_PROVIDER=groq
```

Replace `your_groq_api_key` with your own API key.

**Important:** Never upload your `.env` file or expose your API key on GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access DocuMind.

## 📊 Evaluation

DocuMind includes an evaluation harness to measure retrieval performance using a dataset of **40 questions**.

The dataset contains:

- 10 basic understanding questions
- 10 conceptual questions
- 10 technical questions
- 5 multi-section questions
- 5 unanswerable questions

### Evaluation Results

| Metric | Result |
|---|---:|
| Total Questions | 40 |
| Answerable Questions | 35 |
| Unanswerable Questions | 5 |
| Hit Rate | 97.14% |
| Recall | 87.62% |
| MRR | 0.7640 |
| Page Precision@10 (fixed denominator) | 0.1257 |
| Correctly Rejected Unanswerable Questions | 5/5 |

**Evaluation observations:**

- Relevant information was retrieved for 34 out of 35 answerable questions.
- All 5 unanswerable questions were correctly rejected.
- One answerable question remained a retrieval miss.

These results are from the current evaluation dataset and are not a guarantee of performance on every PDF document.

### Run the Evaluation

From the project root directory:

```bash
python -m evaluation.run_evaluation
```

## 🔍 Retrieval Configuration

The current RAG pipeline uses:

| Parameter | Value |
|---|---:|
| Embedding Model | all-MiniLM-L6-v2 |
| Chunk Size | 800 characters |
| Chunk Overlap | 150 characters |
| Retrieval Top K | 5 |
| Similarity Threshold | 0.40 |

The similarity threshold filters out retrieved chunks that are not sufficiently relevant to the question.

## 🔮 Future Improvements

- Support for multiple document formats.
- Improved retrieval and ranking strategies.
- More comprehensive evaluation datasets.
- Deployment for public access.
- Improved document processing for scanned PDFs.

## 👩‍💻 Author

**Janhavi Patharvat**

Computer Engineering Student | AI/ML Enthusiast

- GitHub: [janhavipatharvat](https://github.com/janhavipatharvat)
- LinkedIn: [Janhavi Patharvat](https://www.linkedin.com/in/janhavi-patharvat-36a5b0374/)

---

⭐ If you find this project useful, consider giving it a star!