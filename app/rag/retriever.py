from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
import uuid

from app.rag.embeddings import watsonx_embedding

# ✅ Unique DB per session
PERSIST_DIR = f"vectorstore/chroma_db_{uuid.uuid4()}"

from PIL import Image
import pytesseract
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe" #removed for deployment


# 🔹 LOAD DOCUMENTS
def document_loader(file):
    if file.lower().endswith(".pdf"):
        loader = PyPDFLoader(file)
        docs = loader.load()

        # ✅ Add metadata (page numbers)
        for i, doc in enumerate(docs):
            doc.metadata["source"] = file
            doc.metadata["page"] = i + 1

        return docs

    elif file.lower().endswith((".png", ".jpg", ".jpeg")):
        try:
            image = Image.open(file)
            image = image.convert("L")
            image = image.resize((image.width * 2, image.height * 2))

            text = pytesseract.image_to_string(image, config='--psm 6')

            if not text.strip():
                text = "No readable text found in image."

        except Exception:
            text = "Image processing not supported in this environment."

        return [Document(
             page_content=text,
             metadata={"source": file, "page": 1}
        )]

    else:
        raise ValueError("Unsupported file type")


# 🔹 SPLIT TEXT (IMPROVED 🔥)
def text_splitter(data):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,        # 👈 slightly smaller = better matching
        chunk_overlap=150,     # 👈 more overlap = better context retention
    )
    return splitter.split_documents(data)


# 🔹 VECTOR DB
def vector_database(chunks):
    embedding_model = watsonx_embedding()

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=PERSIST_DIR
    )

    vectordb.persist()
    return vectordb


# 🔹 RETRIEVER (SMARTER 🔥)
def get_retriever(files):
    all_docs = []

    for file in files:
        data = document_loader(file)

        # ✅ FIX 1: ensure data is not empty
        if data:
            all_docs.extend(data)

    # ✅ FIX 2: stop if no docs
    if not all_docs:
        raise ValueError("No documents loaded from files!")

    chunks = text_splitter(all_docs)

    # ✅ FIX 3: stop if no chunks
    if not chunks:
        raise ValueError("Text splitting resulted in empty chunks!")

    vectordb = vector_database(chunks)

    return vectordb.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 8,
            "fetch_k": 20
        }
    )