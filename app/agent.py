import os

# Set your Hugging Face API key via environment variable: export HUGGINGFACE_API_KEY="your_token"

from langchain.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains.summarize import load_summarize_chain
from langchain.llms import HuggingFaceHub

# Initialize LLM from Hugging Face
llm = HuggingFaceHub(
    repo_id="google/flan-t5-large",
    model_kwargs={"temperature": 0.3, "max_length": 512}
)

# Embeddings
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def process_docs(file_paths):
    docs = []
    for path in file_paths[:5]:
        loader = PyPDFLoader(path)
        docs.extend(loader.load())
    # Split into chunks
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
    chunks = splitter.split_documents(docs)
    # Create vector store
    vectorstore = Chroma.from_documents(chunks, embeddings)
    # Summarize
    chain = load_summarize_chain(llm, chain_type="map_reduce")
    summary = chain.run(docs)
    return summary
