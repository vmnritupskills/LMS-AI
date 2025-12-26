import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.vectorstores import Chroma

def build_kb(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=100)
    docs = splitter.create_documents([text])

    db = Chroma.from_documents(
        docs,
        SentenceTransformerEmbeddings("all-MiniLM-L6-v2"),
        persist_directory="chroma_db"
    )
    db.persist()
