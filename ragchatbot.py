import streamlit as st
import pdfplumber
import hashlib

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma

from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.llms import Ollama

st.set_page_config(page_title="Document Chatbot")

st.title("📄 Document Chatbot")

# --------------------------------------------------
# Session State
# --------------------------------------------------

if "vector_db" not in st.session_state:
    st.session_state.vector_db = None

if "file_hash" not in st.session_state:
    st.session_state.file_hash = None

# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:
    st.header("Upload Document")

    uploaded_file = st.file_uploader(
        "Upload PDF",
        type=["pdf"]
    )

# --------------------------------------------------
# Process PDF
# --------------------------------------------------

if uploaded_file is not None:

    current_hash = hashlib.md5(
        uploaded_file.getvalue()
    ).hexdigest()

    # Only process if a new file is uploaded
    if st.session_state.file_hash != current_hash:

        st.session_state.file_hash = current_hash

        with st.spinner("Reading PDF..."):

            text = ""

            with pdfplumber.open(uploaded_file) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

        # ------------------------------------------
        # Chunking
        # ------------------------------------------

        splitter = RecursiveCharacterTextSplitter(
            separators=["\n\n", "\n", ".", " ", ""],
            chunk_size=1000,
            chunk_overlap=200
        )

        chunks = splitter.split_text(text)

        st.success(f"Created {len(chunks)} chunks")

        # ------------------------------------------
        # Embeddings
        # ------------------------------------------

        embeddings = OllamaEmbeddings(
            model="qwen3-embedding:8b"
        )

        # ------------------------------------------
        # Create Chroma
        # ------------------------------------------

        with st.spinner("Creating vector database..."):

            vector_db = Chroma.from_texts(
                texts=chunks,
                embedding=embeddings,
                collection_name=current_hash,
                persist_directory="./vault_db"
            )

        st.session_state.vector_db = vector_db

        st.success(
            "Document indexed successfully. Ask questions below."
        )

# --------------------------------------------------
# Question Input
# --------------------------------------------------

question = st.text_input(
    "Ask a question about the document"
)

# --------------------------------------------------
# LLM
# --------------------------------------------------

llm = Ollama(
    model="granite3.1-moe:3b",
    temperature=0
)

# --------------------------------------------------
# Answer Question
# --------------------------------------------------

if (
    question
    and st.session_state.vector_db is not None
):

    vector_db = st.session_state.vector_db

    retriever = vector_db.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 5,
            "fetch_k": 15
        }
    )

    docs = retriever.invoke(question)

    context = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
You are a documentation assistant.

Answer ONLY using the provided context.

Rules:
- Use only information found in the context.
- Do not use outside knowledge.
- Do not make assumptions.
- If the answer is not present in the context, respond exactly:
  "I could not find that information in the uploaded document."

Context:
{context}

Question:
{question}

Answer:
"""

    with st.spinner("Thinking..."):

        answer = llm.invoke(prompt)

    st.subheader("Answer")
    st.write(answer)

    with st.expander("Retrieved Context"):

        for i, doc in enumerate(docs, start=1):

            st.markdown(f"### Chunk {i}")
            st.write(doc.page_content)