import os
import pandas as pd
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter



# ---------- EMBEDDINGS ----------
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

# ---------- DB LOCATION ----------
db_location = "./chroma_langchain_db"
vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings
)

# ---------- TEXT SPLITTER ----------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

# ---------- ADD CSV REVIEWS ----------
csv_path = "realistic_restaurant_reviews.csv"
if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    csv_docs = []

    for i, row in df.iterrows():
        doc = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={
                "source": "csv",
                "rating": row["Rating"],
                "date": row["Date"]
            }
        )
        csv_docs.append(doc)

    csv_chunks = text_splitter.split_documents(csv_docs)
    vector_store.add_documents(csv_chunks)

# ---------- ADD PDF DOCUMENTS ----------
pdf_folder = "./pdfs"  # put PDFs here

if os.path.exists(pdf_folder):
    for file in os.listdir(pdf_folder):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(pdf_folder, file))
            pdf_docs = loader.load()

            pdf_chunks = text_splitter.split_documents(pdf_docs)
            vector_store.add_documents(pdf_chunks)

# ---------- RETRIEVER ----------
retriever = vector_store.as_retriever(search_kwargs={"k": 5})

__all__ = ["retriever"]
