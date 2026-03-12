from langchain_community.document_loaders import PyPDFLoader
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
import os

PDF_FOLDER = "../pdfs"
VECTOR_DB = "../vector_db"

def aprender_pdfs():

    docs = []

    for file in os.listdir(PDF_FOLDER):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(f"{PDF_FOLDER}/{file}")
            docs.extend(loader.load())

    embeddings = HuggingFaceEmbeddings()

    db = FAISS.from_documents(docs, embeddings)
    db.save_local(VECTOR_DB)

    print("PDFs aprendidos com sucesso")
