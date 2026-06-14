# 📄 RAG Chatbot - Document Question Answering System

A Retrieval-Augmented Generation (RAG) chatbot built with Streamlit that allows users to upload PDF documents and ask questions about their content using local LLMs via Ollama.

## 🌟 Features

- **PDF Document Upload**: Upload and process PDF files for question answering
- **Intelligent Text Chunking**: Automatically splits documents into manageable chunks with overlap for better context retention
- **Vector Database Storage**: Uses ChromaDB for efficient document embedding storage and retrieval
- **Local LLM Integration**: Powered by Ollama models for privacy-focused, offline operation
- **MMR Retrieval**: Implements Maximal Marginal Relevance for diverse and relevant context retrieval
- **Session Management**: Maintains document state across interactions with file hash verification
- **Context Transparency**: View retrieved document chunks used to generate answers

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **PDF Processing**: pdfplumber
- **LLM Framework**: LangChain
- **Vector Database**: ChromaDB
- **Embeddings**: Ollama (qwen3-embedding:8b)
- **LLM**: Ollama (granite3.1-moe:3b)
- **Text Splitting**: RecursiveCharacterTextSplitter

## 📋 Prerequisites

Before running this application, ensure you have:

1. **Python 3.8+** installed
2. **Ollama** installed and running locally
   - Download from: https://ollama.ai
3. Required Ollama models pulled:
   ```bash
   ollama pull qwen3-embedding:8b
   ollama pull granite3.1-moe:3b
   ```

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd RAG_Chatbot
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Start the application**:
   ```bash
   streamlit run ragchatbot.py
   ```

2. **Upload a PDF document**:
   - Use the sidebar file uploader to select a PDF file
   - Wait for the document to be processed and indexed

3. **Ask questions**:
   - Type your question in the text input field
   - The chatbot will retrieve relevant context and generate an answer
   - View the retrieved document chunks in the expandable section

## 🔧 Configuration

### Chunking Parameters
Located in [`ragchatbot.py`](ragchatbot.py:69-73):
- `chunk_size`: 1000 characters
- `chunk_overlap`: 200 characters
- `separators`: ["\n\n", "\n", ".", " ", ""]

### Retrieval Parameters
Located in [`ragchatbot.py`](ragchatbot.py:134-140):
- `search_type`: "mmr" (Maximal Marginal Relevance)
- `k`: 5 (number of documents to return)
- `fetch_k`: 15 (number of documents to fetch before MMR)

### LLM Settings
Located in [`ragchatbot.py`](ragchatbot.py:118-121):
- `model`: granite3.1-moe:3b
- `temperature`: 0 (deterministic responses)

### Embedding Model
Located in [`ragchatbot.py`](ragchatbot.py:83-85):
- `model`: qwen3-embedding:8b

## 📁 Project Structure

```
RAG_Chatbot/
├── ragchatbot.py          # Main application file
├── requirements.txt       # Python dependencies
├── vault_db/             # ChromaDB vector database storage
│   ├── chroma.sqlite3    # SQLite database
│   └── [collection-ids]/ # Vector embeddings per document
└── README.md             # This file
```

## 🔒 Privacy & Security

- **Local Processing**: All document processing and LLM inference happens locally
- **No External API Calls**: Uses Ollama for embeddings and generation
- **Persistent Storage**: Documents are stored locally in the `vault_db` directory
- **File Hash Verification**: Prevents reprocessing of identical documents

## 🎯 How It Works

1. **Document Upload**: User uploads a PDF file via the Streamlit interface
2. **Text Extraction**: pdfplumber extracts text from all pages
3. **Chunking**: Text is split into overlapping chunks for better context
4. **Embedding**: Each chunk is converted to vector embeddings using Ollama
5. **Storage**: Embeddings are stored in ChromaDB with a unique collection per document
6. **Query**: User asks a question about the document
7. **Retrieval**: MMR algorithm retrieves the most relevant chunks
8. **Generation**: LLM generates an answer based only on retrieved context
9. **Display**: Answer and source chunks are shown to the user

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## 🐛 Troubleshooting

### Ollama Connection Issues
- Ensure Ollama is running: `ollama serve`
- Verify models are installed: `ollama list`

### Memory Issues
- Reduce `chunk_size` or `k` parameters for large documents
- Ensure sufficient RAM for embedding generation

### PDF Processing Errors
- Verify PDF is not password-protected
- Check PDF is not corrupted
- Ensure pdfplumber can extract text (some PDFs are image-based)

## 📧 Support

For issues and questions, please open an issue in the repository.

---

**Built with ❤️ using Streamlit, LangChain, and Ollama**