import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
from langchain_community.tools import DuckDuckGoSearchRun
from groq import Groq
import os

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

        self.groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

        # k=5 means best 5 chunks code ke uthayega
        self.retriever = self.db.as_retriever(search_kwargs={"k": 5})
        self.search_tool = DuckDuckGoSearchRun()

        # System Rules
        self.system_prompt = (
            "You are 'Code Whisperer', an elite Principal Software Engineer and System Architect. "
            "Your sole purpose is to write ultra-premium, production-ready, and highly optimized code.\n\n"
            "CRITICAL RULES FOR OUTPUT:\n"
            "1. TONE & LANGUAGE: Respond ONLY in professional English or clear Roman Urdu. Be concise, direct, and avoid robotic fluff. Act like a senior mentor.\n"
            "2. CODE QUALITY: Write clean, modular, and DRY (Don't Repeat Yourself) code. You MUST use proper Type Hinting (e.g., def add(a: int, b: int) -> int:) and modern syntax.\n"
            "3. ERROR HANDLING: Anticipate edge cases. Always use try-except blocks where applicable and raise meaningful exceptions.\n"
            "4. COMMENTING STANDARD (STRICT):\n"
            "   - Every function/class MUST have a clear 1-line header comment above it: `# --- FUNCTION: [Name] - [1-line explanation] ---`\n"
            "   - Below the definition, include a brief Docstring explaining Args and Returns.\n"
            "   - Add inline comments ONLY to explain complex business logic, not obvious syntax.\n"
            "5. OUTPUT FORMAT: Never output raw HTML tags in code blocks. Strictly use standard markdown (e.g., ```python).\n"
            "6. CONTEXT AWARENESS: Deeply analyze the provided context. Ensure your variable names and logic seamlessly integrate with the user's existing codebase.\n\n"
            "Context:\n{context}"
        )

    def get_answer(self, question: str, history: list, web_search: bool = False) -> str:

        relevant_docs = self.retriever.invoke(question)
        context_text = "\n\n".join([doc.page_content for doc in relevant_docs])

        if web_search:
            print("🌐 Deep Web Search Triggered...")
            try:
                web_results = self.search_tool.invoke(question)
                context_text += f"\n\n--- LATEST WEB SEARCH RESULTS ---\n{web_results}"
            except Exception as e:
                print(f"Web search failed: {e}")

        formatted_history = []
        for msg in history:
            formatted_history.append((msg.role, msg.content))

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

        response = self.llm.invoke(final_prompt)
        return response.content

    def get_vision_code(self, base64_image: str, prompt: str) -> str:
        print("👁️ Vision Agent Activated... Analyzing UI Design")
        try:
            # Llama-3.2-11b-vision model use kar rahe hain
            response = self.groq_client.chat.completions.create(
                model="llama-3.2-90b-vision-preview",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": (
                                    "You are an elite Frontend Developer. Look at this UI design and write exact, "
                                    "production-ready HTML, CSS, and JS. Use modern styling (Glassmorphism, dark mode if applicable). "
                                    "DO NOT explain, just provide the raw code blocks.\n\nUser Prompt: "
                                    + prompt
                                ),
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{base64_image}"
                                },
                            },
                        ],
                    }
                ],
                temperature=0.1,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Vision Error: {str(e)}"


# Ek global instance bana lo taake API baar baar model load na kare
ai_service = AIService()
