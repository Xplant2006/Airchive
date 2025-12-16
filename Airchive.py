from langchain_community.document_loaders import PyPDFDirectoryLoader
import pprint
import os
import faiss
from langchain.chat_models import init_chat_model
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain_community.vectorstores import FAISS

directory_path="./Papers/"
loader=PyPDFDirectoryLoader(path=directory_path)

docs=loader.load()

print(f"Number of documents is: {len(docs)}")

os.environ["GOOGLE_API_KEY"]="YOUR_KEY_HERE"

model=init_chat_model("google_genai:gemini-2.5-flash-lite")

embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

embedding_dim=len(embeddings.embed_query("Hello"))
index=faiss.IndexFlatL2(embedding_dim)

vector_db=FAISS(embedding_function=embeddings,index=index,docstore=InMemoryDocstore(),index_to_docstore_id={})
