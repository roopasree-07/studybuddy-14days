
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder):
    documents = []

    folder_path = Path(folder)

    # Load all PDF files
    for pdf_file in folder_path.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    # Load all TXT files
    for text_file in folder_path.glob("*.txt"):
        loader = TextLoader(
            str(text_file),
            encoding="utf-8"
        )
        documents.extend(loader.load())

    return documents
