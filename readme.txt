<div align="center">

# 🌌 Code Whisperer
### *Private AI Coding Assistant for Developers*

<p>
  <strong>Fast • Private • Context-Aware • Vision-Enabled</strong>
</p>

![Status](https://img.shields.io/badge/Status-MVP%20Completed-success?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge)
![Llama3](https://img.shields.io/badge/Llama--3--Powered-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

# 📖 Overview

**Code Whisperer** is a locally hosted, privacy-first AI coding assistant built to provide a personalized alternative to commercial tools like **GitHub Copilot** and **Cursor AI**.

Powered by **Llama-3**, **FastAPI**, and **ChromaDB**, it leverages a custom **Retrieval-Augmented Generation (RAG)** architecture to understand your codebase, browse the web, and analyze UI screenshots to deliver highly accurate, structured, and context-aware responses.

---

# ✨ Core Features

## 👁️ Vision Agent (Image-to-Code)
Upload any UI screenshot or design mock-up, and the integrated `Llama-3.2-90B-Vision` model will instantly generate pixel-perfect, production-ready HTML and CSS.

## 🌐 Deep Web Search
Seamlessly integrated with DuckDuckGo. When toggled, the AI breaks its knowledge cutoff to fetch the latest documentation, frameworks, and real-time coding solutions directly from the internet.

## 🎙️ Hands-Free Voice Prompting
Native Web Speech API integration allows for frictionless, hands-free coding commands. Just speak, and the assistant types and executes.

## 📂 Code Analysis Pipeline
Directly attach `.py`, `.js`, `.html`, or `.css` files. The engine reads the context dynamically without choking the system memory, allowing for instant debugging.

## 🧠 Intelligent RAG Engine
Custom pipeline that embeds and retrieves relevant local code snippets to provide highly contextual answers based on your existing architecture.

## 💾 Persistent Memory & Edit States
Session management powered by **SQLite** and **SQLAlchemy**. Features Gemini-style message editing, chat history persistence, and a collapsible sidebar for maximum workspace focus.

## 🎨 Premium Developer Interface
Modern glassmorphism-inspired UI with an Obsidian Black theme, AI Blue accents, and dynamic UI elements like message holding states and syntax highlighting.

---

# 🛠️ Technology Stack

* **Backend:** Python, FastAPI, SQLAlchemy, SQLite
* **AI & Machine Learning:** LangChain, Groq API (Llama-3 8B & Llama-3.2 90B Vision), ChromaDB, HuggingFace Embeddings
* **Tools:** DuckDuckGo Search API
* **Frontend:** HTML5, CSS3, JavaScript, Web Speech API

---

# 🏗 Architecture

```text
                ┌────────────────────┐
                │     User Prompt    │
                │ (Text/Voice/Image) │
                └─────────┬──────────┘
                          │
                          ▼
                ┌────────────────────┐
                │      FastAPI       │
                └─────────┬──────────┘
                          │
         ┌────────────────┼────────────────┐
         ▼                ▼                ▼
┌────────────────┐ ┌──────────────┐ ┌──────────────┐
│  RAG Pipeline  │ │ Vision Agent │ │ Web Search   │
│   (ChromaDB)   │ │ (Llama-90B)  │ │(DuckDuckGo)  │
└─────────┬──────┘ └──────┬───────┘ └──────┬───────┘
          │               │                │
          └───────────────┼────────────────┘
                          ▼
                ┌────────────────────┐
                │ Context Aggregator │
                └─────────┬──────────┘
                          ▼
                ┌────────────────────┐
                │ Llama-3 Generation │
                └─────────┬──────────┘
                          ▼
                ┌────────────────────┐
                │ Dark Luxury UI     │
                └────────────────────┘



🚀 Next Up (V2 Roadmap)
[ ] Dynamic RAG Auto-Save: Automatically embed newly generated functions back into the ChromaDB memory.

[ ] Multi-Agent Orchestration: Specialized backend and frontend agents collaborating on complex tasks.

🌌 Code Whisperer
Architected for developers. Built for privacy. Designed for productivity.

Designed & Engineered by Muhammad Zeeshan
