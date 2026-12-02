from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()

pdf_path = "data/ISO 13485.pdf"

loader = PyPDFLoader(pdf_path)
documents = loader.load()

import os

pdf_path = "data/ISO 13485.pdf"

print("File exists:", os.path.exists(pdf_path))

loader = PyPDFLoader(pdf_path)
docs = loader.load()

print("Pages loaded:", len(docs))

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100
)

docs = splitter.split_documents(documents)

embedding = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

print("Total chunks:", len(docs))

if len(docs) > 0:
    print("First chunk:")
    print(docs[0].page_content[:200])

try:
    test = embedding.embed_query("Hello World")
    print("Embedding length:", len(test))
except Exception as e:
    print("Embedding Error:", e)

vectordb = Chroma.from_documents(
    docs,
    embedding,
    persist_directory="chroma_db"
)

print("Vector DB Created")