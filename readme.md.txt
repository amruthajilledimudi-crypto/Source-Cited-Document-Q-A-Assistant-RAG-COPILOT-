# 🤖 RAG Copilot – Agentic AI Document Research Assistant

## 📌 Overview

RAG Copilot is an AI-powered document research assistant that allows users to upload PDF documents, ask questions in natural language, and receive relevant answers based on the uploaded content.

Instead of manually reading lengthy documents, users can retrieve information quickly through an intelligent AI system. The application uses Retrieval-Augmented Generation (RAG) combined with AI agents to retrieve relevant information, generate answers, verify responses, and provide source references.

## 🎯 Objectives

- Reduce the time required to search through lengthy documents.
- Provide accurate and context-based answers from uploaded PDFs.
- Improve answer reliability through verification.
- Support document research using natural language queries.
- Provide source references for better transparency.

## ✨ Features

- Upload multiple PDF documents.
- Extract text from PDF files.
- Automatically split documents into smaller chunks.
- Generate text embeddings for semantic search.
- Store document embeddings in ChromaDB.
- Search for relevant information based on user queries.
- AI-powered query planning and expansion.
- Evidence-based answer generation.
- Answer verification and retry mechanism.
- Source citations with document names and page numbers.
- Interactive chat interface using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface and web application |
| ChromaDB | Vector database for storing and retrieving embeddings |
| Sentence Transformers | Generating text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| PyMuPDF (fitz) | Extracting text from PDF documents |
| OpenRouter | Accessing AI models through an API |
| NVIDIA Nemotron | AI model for planning, analysis, and verification |
| OpenAI Python SDK | API communication with OpenRouter |
| python-dotenv | Managing environment variables |

## 🏗️ System Architecture

The project consists of three main modules:

### 1. Document Processing & Retrieval
- Extracts text from uploaded PDF files.
- Splits text into chunks.
- Generates embeddings.
- Stores chunks, vectors, and metadata in ChromaDB.
- Retrieves relevant document passages using semantic similarity.

### 2. Agentic AI & Answer Generation
- Planning Agent generates alternative search queries.
- Analysis Agent generates answers using retrieved evidence.
- Verification Agent checks whether the generated answer is supported.
- Retry mechanism attempts to correct unsupported answers.

### 3. Application Interface
- Provides PDF upload functionality.
- Displays document processing status.
- Supports interactive question-and-answer conversations.
- Displays answers, citations, evidence, and verification details.

## 🔄 Workflow

### Phase 1: Document Processing

1. User uploads PDF documents.
2. Text is extracted using PyMuPDF.
3. Extracted text is divided into chunks.
4. Sentence Transformer generates embeddings.
5. Chunks, embeddings, and metadata are stored in ChromaDB.

### Phase 2: Question Answering

1. User enters a question.
2. Planning Agent generates alternative queries.
3. Queries are used to search ChromaDB.
4. Relevant passages are retrieved and deduplicated.
5. Analysis Agent generates an answer using the retrieved evidence.
6. Verification Agent checks the answer and its supporting evidence.
7. If the answer is unsupported, the system attempts correction and re-verification.
8. The final answer and source references are displayed to the user.

## 🧠 Agent Workflow

- **Planning Agent:** Generates alternative search queries to improve retrieval.
- **Analysis Agent:** Generates answers based on retrieved document evidence.
- **Verification Agent:** Checks whether the answer is supported by the retrieved evidence.
- **Orchestrator:** Coordinates the agents and manages the overall workflow.

## 📊 Configuration

| Parameter | Value |
|---|---|
| Chunk Size | 1000 characters |
| Chunk Overlap | 150 characters |
| Alternative Queries | 3 |
| Retrieval Results | Top 5 per query |
| Maximum Evidence Chunks | 12 |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| LLM | NVIDIA Nemotron via OpenRouter |

## 📁 Project Structure

```text
RAG_COPILOT/
│
├── app.py
├── agent.py
├── document_processor.py
├── requirements.txt
├── .env
├── sample.pdf
├── test_api.py
├── test_pdf.py
│
├── chroma_db/
├── chroma_test/
├── RAG-COPILOT-PRESENTATION/
└── venv/
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10+
- Git
- OpenRouter API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/RAG-COPILOT.git
```

### 2. Navigate to the project directory

```bash
cd RAG-COPILOT
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project root and add your OpenRouter API key:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Replace `your_openrouter_api_key` with your actual API key.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, typically at:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Open the RAG Copilot application.
2. Upload one or more PDF documents.
3. Process the uploaded documents.
4. Enter a question related to the documents.
5. Receive an AI-generated answer with supporting sources.
6. Review retrieved evidence and verification results.

## ⚠️ Limitations

- Currently supports PDF documents only.
- Scanned PDFs without extractable text are not supported.
- OCR functionality is not implemented.
- AI-generated answers may not always be completely accurate.
- Internet connectivity is required for API-based AI generation.
- Verification is AI-based and does not guarantee complete correctness.

## 🔮 Future Enhancements

- Support for DOCX, TXT, PPTX, and XLSX files.
- OCR support for scanned documents.
- Improved retrieval and reranking techniques.
- Enhanced answer verification.
- Multimodal document understanding.
- Improved handling of large document collections.

## 👥 Team Contributions

- **Member 1:** PDF Processing, Chunking, Embeddings, and RAG Retrieval.
- **Member 2:** Agentic AI, Query Planning, Answer Generation, Verification, and Retry Workflow.
- **Member 3:** Streamlit UI, Application Integration, and Session Management.

## 💡 Use Cases

- Academic research and study materials.
- Research paper analysis.
- Corporate document search.
- Technical documentation.
- Reports and manuals.
- Knowledge extraction from multiple PDFs.

---

**RAG Copilot – Making document research faster, smarter, and easier with AI.**
