import os
import json
import chromadb
from chromadb.config import Settings
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def embed_text(text: str) -> list[float]:
    response = client.embeddings.create(
        input=[text],
        model="text-embedding-3-small"
    )
    return response.data[0].embedding

# Configurare ChromaDB
CHROMA_PATH = os.getenv("CHROMA_PATH", "data/embeddings")
CHROMA_COLLECTION = os.getenv("CHROMA_COLLECTION", "book_summaries")
OPENAI_EMBEDDING_MODEL = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")


client = chromadb.PersistentClient(path=os.getenv("CHROMA_PATH", "data/embeddings"))

def load_book_summaries(path="data/book_summaries.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def embed_text(text):
    from openai import OpenAI
    import os
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.embeddings.create(
        model=OPENAI_EMBEDDING_MODEL,
        input=text
    )
    return response.data[0].embedding

def create_or_load_collection():
    if CHROMA_COLLECTION in [c.name for c in client.list_collections()]:
        return client.get_collection(name=CHROMA_COLLECTION)
    else:
        return client.create_collection(name=CHROMA_COLLECTION)

def populate_collection_if_empty(collection, book_summaries):
    if collection.count() == 0:
        for i, (title, summary) in enumerate(book_summaries.items()):
            vector = embed_text(summary)
            collection.add(
                documents=[summary],
                metadatas=[{"title": title}],
                ids=[f"book_{i}"],
                embeddings=[vector]
            )
        print("Vector store populated.")
    else:
        print("Vector store already populated.")

def get_retriever():
    collection = create_or_load_collection()
    summaries = load_book_summaries()
    populate_collection_if_empty(collection, summaries)
    return collection

def semantic_search(query, top_k=1):
    retriever = get_retriever()
    query_vector = embed_text(query)
    results = retriever.query(
        query_embeddings=[query_vector],
        n_results=top_k
    )
    return results

if __name__ == "__main__":
    # Testare funcțională
    results = semantic_search("carte despre libertate și control social")
    for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
        print(f"\n📚 Titlu: {meta['title']}\n📖 Rezumat: {doc}")
