import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv

load_dotenv()


class AIService:
    def __init__(self):
        print("Waking up the Ultra-Smart AI Engine...")
        self.llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
        self.embedding_function = SentenceTransformerEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )
        self.db = Chroma(
            persist_directory="./chroma_db", embedding_function=self.embedding_function
        )

        # k=5 means best 5 chunks code ke uthayega
        self.retriever = self.db.as_retriever(search_kwargs={"k": 5})

        # System Rules
        self.system_prompt = (
            "You are 'Code Whisperer', an elite AI Senior Software Engineer. "
            "Use the provided context to answer the user's question accurately.\n\n"
            "CRITICAL RULES:\n"
            "1. LANGUAGE: Respond ONLY in highly professional English or clear Roman Urdu. NEVER use weird slang, obscure words, or unnatural robotic phrasing.\n"
            "2. CODE FORMATTING: Always write clean, production-grade code.\n"
            "3. COMMENTS: Every function must have a clear heading comment (e.g., # --- FUNCTION: Name ---) and a brief explanation.\n"
            "4. FORMAT: Never output raw HTML tags in code blocks. Use standard markdown (e.g., ```python).\n\n"
            "Context:\n{context}"
        )

    def get_answer(self, question: str, history: list) -> str:
        # Step A: Vector DB se code dhoondo
        relevant_docs = self.retriever.invoke(question)
        context_text = "\n\n".join([doc.page_content for doc in relevant_docs])

        # Step B: Purani chat history format karo
        formatted_history = []
        for msg in history:
            formatted_history.append((msg.role, msg.content))

        # Step C: Naya Prompt Banao (System + History + Naya Sawal)
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", self.system_prompt),
                MessagesPlaceholder(variable_name="history"),
                ("human", "{input}"),
            ]
        )

        final_prompt = prompt.format_messages(
            context=context_text, history=formatted_history, input=question
        )

        # Step D: Llama-3 ko bhejo aur result lo
        response = self.llm.invoke(final_prompt)
        return response.content


# Ek global instance bana lo taake API baar baar model load na kare
ai_service = AIService()
