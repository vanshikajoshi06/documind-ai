# ✨ DocuMind AI

🚀 **DocuMind AI** is an intelligent document-based assistant that allows users to interact with PDFs and images using natural language. It leverages AI-powered Retrieval-Augmented Generation (RAG) to extract, analyze, and answer questions directly from uploaded documents.

---

## 🔗 Live Demo

👉 https://huggingface.co/spaces/Vanshikaa06/documind-ai

---

## 📌 Features

* 📄 Upload PDFs and Images
* 🔍 Ask questions based on document content
* 🧠 AI-powered contextual answers (RAG)
* 📝 Extract full text from images (OCR mode)
* 📊 Summarize documents
* 🔑 Generate key points
* 💬 Explain document content clearly
* ⚡ Fast and accurate responses

---

## 🛠️ Tech Stack

* **Frontend:** Gradio
* **Backend:** Python
* **AI/LLM:** IBM Watsonx AI
* **Framework:** LangChain
* **Vector Store:** ChromaDB
* **OCR:** Document Loader (image text extraction)

---

## ⚙️ How It Works

1. User uploads a document (PDF/Image)
2. Documents are processed and split into chunks
3. Embeddings are generated and stored in vector database
4. User query is matched with relevant chunks
5. LLM generates answers using retrieved context

---

## 📁 Project Structure

```
documind-ai/
│
├── app/
│   ├── rag/
│   ├── frontend/
│   ├── memory/
│   ├── agents/
│   └── llm/
│
├── app.py
├── requirements.txt
├── packages.txt
└── README.md
```

---

## 🚀 Installation (Run Locally)

```bash
git clone https://github.com/vanshikajoshi06/documind-ai.git
cd documind-ai
pip install -r requirements.txt
python app.py
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```
WATSONX_APIKEY=your_api_key
WATSONX_URL=your_url
WATSONX_PROJECT_ID=your_project_id
```

---

## 🎯 Use Cases

* 📚 Academic document analysis
* 🧾 Report summarization
* 📖 Quick understanding of PDFs
* 🖼️ Extracting text from images
* 🤖 AI-powered study assistant

---

## 👩‍💻 Author

**Vanshika Joshi**
GitHub: https://github.com/vanshikajoshi06

---

## ⭐ Acknowledgements

* Hugging Face Spaces
* IBM Watsonx AI
* LangChain

---

## 📢 Note

This project is built for educational purposes and demonstrates the use of AI in document understanding and interaction.

---
