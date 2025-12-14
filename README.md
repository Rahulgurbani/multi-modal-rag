
# 🌟 Multi-Modal Document Intelligence System (RAG)

Hi there! Thanks for checking out this project.  
This repository contains a **smart, multi-modal Retrieval-Augmented Generation (RAG) system** that lets you upload a PDF and instantly ask questions about it — with answers grounded in the document and supported by **page-level citations**.

It’s designed to feel simple for the user, while being technically solid under the hood.

---

## 🚀 What This Project Does

- **Uploads any PDF through a clean web UI**
- Extracts **text, tables, and even OCR from images**
- Breaks content into meaningful chunks
- Generates embeddings using `all-mpnet-base-v2`
- Stores everything in a **FAISS vector database**
- Lets you ask natural-language questions about the document
- Returns answers + **exact source pages** for explainability

In short:  
👉 *You upload the document. The system reads it. You ask questions. It answers with proof.*

---

## 🧠 Behind the Scenes (Quick Overview)

Here’s the pipeline powering the system:

```
PDF Upload
   ↓
Multi-Modal Document Ingestion
   ↓
Smart Chunking (Semantic + Structural)
   ↓
Embeddings Generation
   ↓
FAISS Vector Indexing
   ↓
Query → Retrieval → Grounded Answer + Citations
```

---

## 📂 Project Structure

```
MULTI_MODAL_RAG/
│
├── data/
│   ├── raw/          # Uploaded PDFs
│   ├── processed/    # Intermediate outputs
│   └── index/        # FAISS index + metadata
│
├── src/
│   ├── ingestion/    # PDF ingestion pipeline
│   ├── chunking/     # Smart chunking logic
│   ├── embeddings/   # Embeddings + FAISS
│   ├── qa/           # RAG question answerer
│   └── app.py        # Streamlit UI
│
├── requirements.txt
└── README.md
```

---

## ▶️ Getting Started

### 1. Create a Virtual Environment
```bash
py -3.11 -m venv rag_env
rag_env\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the App
```bash
py -3.11 -m streamlit run src/app.py
```

Then open your browser at:  
👉 http://localhost:8501

---

## 💬 How to Use the App

1. Upload your PDF  
2. Click **Run Ingestion & Indexing**  
3. Ask questions like:
   - *What is the economic outlook?*  
   - *What does Table 1 say about GDP?*  
   - *What risks are mentioned?*
4. Get answers with **source page numbers** for trust and transparency.

---

## 📝 What This Project Shows

- How to build a real-world **RAG pipeline**
- How to handle **multi-modal PDFs** (text + tables + images)
- How to generate **explainable AI answers**
- How to build a small but powerful **AI-powered document assistant**

---

## ⚠️ Limitations (For Now)

- OCR quality depends on the original PDF  
- One document at a time  
- LLM generation can be upgraded with OpenAI or local models  

---

## ⭐ Future Enhancements

- Better answer generator (OpenAI / Llama3)
- Support multiple documents
- Deploy as a cloud service (Render / AWS)
- Add cross-modal re-ranking for more precise retrieval

---

## 👤 Author

Rahul Gurbani   

If you found this helpful or want improvements, feel free to reach out! 🚀
