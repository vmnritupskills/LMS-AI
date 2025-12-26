from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
import chromadb

def generate_questions(payload):
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    client = chromadb.Client(
        settings=chromadb.Settings(
            persist_directory="./chroma_db",
            anonymized_telemetry=False
        )
    )

    vectordb = Chroma(
        client=client,
        collection_name="questions",
        embedding_function=embeddings
    )

    topic = payload["topic"]

    docs = vectordb.similarity_search(topic, k=3)

    return {
        "questions": [doc.page_content for doc in docs]
    }
