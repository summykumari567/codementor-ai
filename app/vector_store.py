import chromadb
from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load embedding model
embedding_model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Persistent Chroma client
chroma_client = chromadb.PersistentClient(path="chroma_db")


def get_collection(name: str):
    return chroma_client.get_or_create_collection(name=name)


def embed_text(text: str):
    return embedding_model.encode(text).tolist()


# ================= REPO ================= #

def add_repo_documents(text: str, repo_name: str):
    collection = get_collection(repo_name)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)

    embeddings = [embed_text(chunk) for chunk in chunks]
    ids = [f"{repo_name}_{i}" for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )


def search_repo(query: str, repo_name: str, k: int = 5):
    collection = get_collection(repo_name)
    query_embedding = embed_text(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    documents = results.get("documents", [[]])[0]
    return "\n\n".join(documents)


# ================= RESUME ================= #

def add_resume_documents(text: str):
    collection = get_collection("resume_collection")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=100
    )

    chunks = splitter.split_text(text)

    embeddings = [embed_text(chunk) for chunk in chunks]
    ids = [f"resume_{i}" for i in range(len(chunks))]

    collection.add(
        documents=chunks,
        embeddings=embeddings,
        ids=ids
    )


def search_resume(query: str, k: int = 5):
    collection = get_collection("resume_collection")
    query_embedding = embed_text(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=k
    )

    documents = results.get("documents", [[]])[0]
    return "\n\n".join(documents)