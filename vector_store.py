import chromadb

from embedding_service import generate_embedding
from sample_data import requirements_data

# Create ChromaDB client
#client = chromadb.Client()
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Create collection
collection = client.get_or_create_collection(
    name="requirements_collection"
)
def store_requirements():

    for index, requirement in enumerate(requirements_data):

        embedding = generate_embedding(requirement)

        collection.add(
            documents=[requirement],
            embeddings=[embedding],
            ids=[str(index)]
        )

    print("Requirements stored successfully.")
    
    
def search_similar_requirements(query):

    query_embedding = generate_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=1
    )

    return results["documents"][0]