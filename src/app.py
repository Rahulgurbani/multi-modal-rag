import streamlit as st
import os

from ingestion.ingest import ingest_document
from chunking.chunker import smart_chunk
from embeddings.embedder import VectorStore
from qa.generator import RAGQA

st.set_page_config(
    page_title="Multi-Modal RAG System",
    layout="wide"
)

st.title("📄 Multi-Modal Document Intelligence (RAG)")

# ---------- Sidebar ----------
st.sidebar.header("📤 Document Ingestion")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

if uploaded_file:
    os.makedirs("data/raw", exist_ok=True)
    pdf_path = os.path.join("data/raw", uploaded_file.name)

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.read())

    st.sidebar.success("PDF uploaded successfully")

    if st.sidebar.button("Run Ingestion & Indexing"):
        with st.spinner("Ingesting document..."):
            blocks = ingest_document(pdf_path)

        with st.spinner("Chunking content..."):
            chunks = smart_chunk(blocks)

        with st.spinner("Building vector index..."):
            store = VectorStore()
            store.build(chunks)
            store.save()

        st.sidebar.success("Document indexed and ready for QA!")

# ---------- QA Section ----------
st.header("💬 Ask Questions About the Document")

if os.path.exists("data/index/index.faiss"):
    qa = RAGQA()

    question = st.text_input("Enter your question")

    if question:
        with st.spinner("Generating answer..."):
            answer = qa.answer(question)

        st.subheader("📌 Answer")
        st.write(answer)
else:
    st.info("Please upload and ingest a document first.")
