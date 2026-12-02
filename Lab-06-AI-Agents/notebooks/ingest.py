from pathlib import Path
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

# Load all PDF documents
pdf_files = sorted(Path("data").glob("*.pdf"))
documents = []

for pdf in pdf_files:
    loader = PyMuPDFLoader(str(pdf))
    pages = loader.load()
    documents.extend(pages)
    print(f"Loaded: {pdf.name}")

print(f"Total PDFs loaded: {len(pdf_files)}")
print(f"Total pages loaded: {len(documents)}")

if not documents:
    raise ValueError("No PDF documents found.")

# Split documents into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} text chunks")

# Load embedding model
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

# Store documents in ChromaDB
vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# Clear old data to prevent duplicates
vectorstore.reset_collection()

vectorstore.add_documents(chunks)

print("Multiple PDF ingestion completed successfully!")