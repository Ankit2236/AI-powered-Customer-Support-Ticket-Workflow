
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from functools import lru_cache


BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "documents"
FAISS_DIR = BASE_DIR / "faiss_index"


def create_vector_store():

    documents = []

    # Load PDF files
    for pdf_file in DOCUMENTS_DIR.glob("*.pdf"):
        loader = PyPDFLoader(str(pdf_file))
        documents.extend(loader.load())

    # Load TXT files
    for txt_file in DOCUMENTS_DIR.glob("*.txt"):
        content = txt_file.read_text(encoding="utf-8")

        documents.append(
            Document(
                page_content=content,
                metadata={"source": str(txt_file)}
            )
        )

    if not documents:
        raise ValueError("No documents found in documents folder.")

    # Split documents
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    # Create embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Create FAISS vector store
    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    FAISS_DIR.mkdir(parents=True, exist_ok=True)
    vector_store.save_local(str(FAISS_DIR))

    print("Knowledge base created successfully!")

    return vector_store



@lru_cache(maxsize=1)
def load_vector_store():

    print("Loading FAISS vector store...")

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    if not FAISS_DIR.exists():
        raise FileNotFoundError(
            "FAISS index not found. Create knowledge base first."
        )

    return FAISS.load_local(
        str(FAISS_DIR),
        embeddings,
        allow_dangerous_deserialization=True
    )

def retrieve_knowledge(query: str, k: int = 3):

    vector_store = load_vector_store()

    results = vector_store.similarity_search(query, k=k)

    return [
        document.page_content
        for document in results
    ]
