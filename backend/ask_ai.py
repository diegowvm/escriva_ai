from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings

VECTOR_DB = "../vector_db"

embeddings = HuggingFaceEmbeddings()

db = FAISS.load_local(VECTOR_DB, embeddings)

query = input("Pergunta: ")

docs = db.similarity_search(query)

for d in docs:
    print(d.page_content)
