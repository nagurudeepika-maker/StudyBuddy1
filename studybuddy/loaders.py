
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder):
    documents = []

    folder_path = Path(folder)

    # Load all PDF files
    for file in folder_path.glob("*.pdf"):
        loader = PyPDFLoader(str(file))
        documents.extend(loader.load())

    # Load all TXT files
    for file in folder_path.glob("*.txt"):
        loader = TextLoader(
            str(file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

    return documents
