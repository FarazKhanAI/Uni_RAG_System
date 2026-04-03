import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_mistralai import MistralAIEmbeddings
from langchain_chroma import Chroma

# Disable telemetry for cleaner output
os.environ["CHROMA_TELEMETRY"] = "False"

load_dotenv()
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")

if not MISTRAL_API_KEY:
    raise ValueError("MISTRAL_API_KEY not found in .env file")
else:
    print("MISTRAL_API_KEY loaded successfully")

pdf_path = r"UG-Porspectus-2024-25.pdf"

print(f"Loading PDF from {pdf_path}")
loader = PyPDFLoader(pdf_path)
documents = loader.load()
print(f"Loaded {len(documents)} pages")

print("Splitting documents into chunks")
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,      # increased from 500
    chunk_overlap=50,    # increased from 50
    separators=["\n\n", "\n", ". ", " ", ""]
)
chunks = text_splitter.split_documents(documents)
print(f"Created {len(chunks)} chunks")

print("Creating embeddings and saving to ChromaDB")
embeddings = MistralAIEmbeddings(model="mistral-embed", api_key=MISTRAL_API_KEY)

persist_directory = r"chroma_db"


print(f"Persisting vector database to {persist_directory}")

chunk_ids = [f"chunk_{i}" for i in range(len(chunks))]
for chunk, cid in zip(chunks, chunk_ids):
    chunk.metadata["id"] = cid          # <-- THIS IS THE FIX

# Now save to Chroma
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    ids=chunk_ids,                      # optional but consistent
    persist_directory=persist_directory
)

print(f"Vector database saved to {persist_directory}")
print("IDs are now sequential: chunk_0, chunk_1, ...")