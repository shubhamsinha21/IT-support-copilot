import time

from pinecone import Pinecone, ServerlessSpec
from langchain_pinecone import PineconeVectorStore
from langchain_huggingface import HuggingFaceEmbeddings

from app.core.config import get_settings

settings = get_settings()

_embeddings = None
_vectorstore = None

EMBEDDING_DIMENSION = 384

def get_embeddings():
    global _embeddings
    
    if _embeddings is None:
        _embeddings = HuggingFaceEmbeddings(
            model_name=settings.embedding_model,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True},
        )
    
    return _embeddings

# function to manage index
def ensure_index():
    if not settings.pinecone_api_key:
        raise RuntimeError("PINECONE_API_KEY is missing")
    
    
    pc = Pinecone(api_key=settings.pinecone_api_key)
    
    index_names = pc.list_indexes().names()
    
    if settings.pinecone_index_name in index_names:
        index_info = pc.describe_index(settings.pinecone_index_name)
        
        if index_info.dimension != EMBEDDING_DIMENSION:
            raise RuntimeError(
                f"Pinecone index dimension mismatch. "
                f"Expected {EMBEDDING_DIMENSION}, "
                f"found {index_info.dimension}."
            )
            
    else:
        pc.create_index(
            name=settings.pinecone_index_name,
            dimension=EMBEDDING_DIMENSION,
            metric="cosine",
            spec=ServerlessSpec(
                cloud="aws",
                region="us-east-1",
            ),
        )

        while not pc.describe_index(
            settings.pinecone_index_name
        ).status["ready"]:
            time.sleep(1)
    return pc.Index(settings.pinecone_index_name)

# function for storing vectors inside pinecone

def get_vectorstore():
    global _vectorstore
    
    if _vectorstore is None:
        index = ensure_index()
        _vectorstore = PineconeVectorStore(
            index=index,
            embedding=get_embeddings(),
            namespace=settings.pinecone_namespace
        )
        
    return _vectorstore

# function to retrive data
def get_retriever():
    return get_vectorstore().as_retriever(search_kwargs={"k": settings.top_k})

# function to add documents (chunks)
def add_documents(chunks):
    store = get_vectorstore()
    return store.add_documents(chunks)