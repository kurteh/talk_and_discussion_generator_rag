import chromadb
from sentence_transformers import SentenceTransformer

from src.ingestion.load_docs import load_documents
from src.ingestion.chunk import chunk_documents

BASE_MODEL = "BAAI/bge-small-en-v1.5"


def build_index():
    documents = load_documents()
    nodes = chunk_documents(documents)

    print(f"Loaded {len(documents)} docs")
    print(f"Created {len(nodes)} chunks")

    model = SentenceTransformer(BASE_MODEL)

    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_or_create_collection("general_conference")

    BATCH_SIZE = 4000

    for i in range(0, len(nodes), BATCH_SIZE):
        batch = nodes[i:i + BATCH_SIZE]

        texts = [n.text for n in batch]
        embeddings = model.encode(texts).tolist()
        metadatas = [n.metadata for n in batch]
        ids = [f"chunk_{i + j}" for j in range(len(batch))]

        collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )

    print("Index built successfully.")


if __name__ == "__main__":
    build_index()