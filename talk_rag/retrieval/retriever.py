import chromadb

from sentence_transformers import SentenceTransformer


embed_model = SentenceTransformer(
    "BAAI/bge-small-en-v1.5"
)


client = chromadb.PersistentClient(
    path="./chroma_db"
)


collection = client.get_collection(
    name="general_conference"
)

def retrieve(query: str, n_results: int = 5):

    query_embedding = embed_model.encode(
        [query]
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    return documents, metadatas