import os
from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

# 1. Directory se saari files uthao
loader = DirectoryLoader("./my_code", glob="**/*.py", loader_cls=TextLoader)
documents = loader.load()

# 2. Files ko tukron (chunks) mein toro
text_splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=20)
texts = text_splitter.split_documents(documents)

# 3. Embeddings (Text ko numbers mein badlo)
embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")

# 4. Vector DB mein save karo (The "Nichor" saving part)
db = Chroma.from_documents(texts, embedding_function, persist_directory="./chroma_db")

print("Librarian Agent: Files are processed and stored in Vector Database, Sir!")
