
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from .loaders import load_all


def split_docs(docs):
    """Split documents into smaller chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks


def get_embeddings():
    """Load the Hugging Face embedding model."""

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def build_index(folder="data", persist_directory="./chroma_db"):
    """Create and store document embeddings in Chroma."""

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    if not store.get(limit=1)["ids"]:

        print("Building vector database...")

        docs = load_all(folder)

        chunks = split_docs(docs)

        store.add_documents(chunks)

        print("Documents stored successfully!")

    else:
        print("Vector database already exists!")

    return store


def get_retriever(k=4, search_type="similarity"):
    """Create a retriever for searching relevant documents."""

    store = build_index()

    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever