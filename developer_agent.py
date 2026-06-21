import os
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# 1. API key load karo
load_dotenv()

# 2. Dimaag (Groq/Llama-3) load karo
llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)

# 3. Purani Library (Database) load karo jo Librarian ne banai thi
print("Loading Vector Database...")
embedding_function = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
db = Chroma(persist_directory="./chroma_db", embedding_function=embedding_function)

# Retriever setup (Best 2 chunks dhoondhne ke liye)
retriever = db.as_retriever(search_kwargs={"k": 5})

# 4. AI ko instruction dena (System Prompt)
system_prompt = (
    "You are an elite Developer Agent. Use the provided context (code snippets) to answer the user's question accurately. "
    "If the context doesn't contain the answer, just say 'I cannot find this in the codebase'.\n\n"
    "Context:\n{context}"
)
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
    ]
)

# 5. Apna Sawal Poocho
question = (
    "Tell me what functions are available in the string_ops file and what they do?"
)
print(f"\nUser: {question}")
print("Developer Agent is reading the code and thinking...\n")

# --- THE MANUAL RAG MAGIC (No chains required) ---

# Step A: Vector DB se relevant code dhoondo (Librarian ka kaam)
relevant_docs = retriever.invoke(question)

# Step B: Jo code mila, usay ek single text string mein jor lo
context_text = "\n\n".join([doc.page_content for doc in relevant_docs])

# Step C: Prompt ke andar Code (Context) aur apna Sawal (Input) daal do
final_prompt = prompt.format_messages(context=context_text, input=question)

# Step D: Yeh final packet Llama-3 ko bhejo aur jawab lo (Developer ka kaam)
response = llm.invoke(final_prompt)

print(f"🤖 Developer Agent:\n{response.content}")
