# 🚀 CodeMentor AI

Multi-User AI Agent that understands:

- 📂 GitHub Repositories
- 📄 Resumes (CV)
- 🌍 General Questions

Built using:

- FastAPI (Backend API)
- Streamlit (Frontend UI)
- ChromaDB (Vector Database)
- Sentence Transformers (Embeddings)
- Local / LLM-based reasoning

---

# 🧠 What This Project Does

CodeMentor AI is a multi-context AI agent system that:

1. Ingests a GitHub repository
2. Embeds code into a vector database
3. Answers architecture / code questions
4. Ingests resume text
5. Reviews, rates, and improves resumes
6. Falls back to general AI answers
7. Supports multiple users simultaneously

---

# 🏗 Architecture


Frontend (Streamlit)
|
v
Backend (FastAPI)
|
v
Vector Store (ChromaDB)
|
v
Embedding Model (MiniLM)
|
v
LLM (Local / API)


---

# 👥 Multi-User System

Each browser session gets a unique `user_id`.

Structure:


USER_SESSIONS = {
user_id: {
active_repo: repo_name
}
}


This ensures:

- User A repo does NOT affect User B
- Resume context is isolated per user
- SaaS-ready architecture

---

# 📂 Features

## 1️⃣ Repository Mode

- Paste GitHub repo URL
- System clones repo
- Splits code into chunks
- Embeds into vector DB
- Answers architecture questions

Example:


Explain HTTP sessions
Which file manages retries?
Explain routing system


---

## 2️⃣ Resume Mode

- Paste resume text
- System embeds resume
- Reviews resume intelligently

Example:


Rate my resume out of 10
What skills are missing?
Improve my experience section


---

## 3️⃣ General Mode

If no repo or resume context exists:


What is artificial intelligence?
Explain transformers


---

# 🛠 Tech Stack

| Layer | Technology |
|--------|------------|
| Backend | FastAPI |
| Frontend | Streamlit |
| Vector DB | ChromaDB |
| Embeddings | sentence-transformers |
| Repo Cloning | GitPython |
| LLM | Local / OpenAI compatible |

---

# 📦 Installation (Local Development)

## 1️⃣ Clone Repository


git clone <your-repo-url>
cd codementor-ai


---

## 2️⃣ Create Virtual Environment


python -m venv .venv
.venv\Scripts\Activate.ps1


---

## 3️⃣ Install Dependencies


pip install -r requirements.txt


---

## 4️⃣ Run Backend


uvicorn app.main:app --reload


Runs on:


http://127.0.0.1:8000


---

## 5️⃣ Run Frontend (New Terminal)


streamlit run frontend.py


Runs on:


http://localhost:8501


---

# 🌍 Multi-User Testing

1. Open normal browser → `http://localhost:8501`
2. Open incognito browser → `http://localhost:8501`
3. Ingest different repos
4. Ask different questions

Contexts will NOT interfere.

---

# 📁 Project Structure


codementor-ai/
│
├── app/
│ ├── main.py
│ ├── vector_store.py
│ ├── repo_manager.py
│ ├── llm.py
│
├── frontend.py
├── requirements.txt
├── Procfile
├── README.md


---

# 🔐 Environment Variables (Optional)


API_URL=http://127.0.0.1:8000

OPENAI_API_KEY=your_key


Frontend automatically reads:


API_URL = os.getenv("API_URL", "http://127.0.0.1:8000
")


---

# 🚀 Deployment (Render Example)

## Build Command


pip install -r requirements.txt


## Start Command


streamlit run frontend.py --server.port=$PORT --server.address=0.0.0.0


---

# 🎯 Production Capabilities

- Multi-user session isolation
- Context-aware routing
- Resume + Code dual mode
- Deterministic fallback
- SaaS-ready backend structure
- Deployable on cloud platforms

---

# 🧠 Future Improvements

- Authentication system
- Persistent database for users
- File upload for resumes (PDF support)
- Streaming LLM responses
- Conversation memory
- Agent tool calling
- Docker containerization

---

# 📌 Author

Built as an AI Agent Architecture project demonstrating:

- RAG (Retrieval Augmented Generation)
- Multi-context AI routing
- Vector search systems
- Multi-user SaaS-ready backend design

---

# ⭐ If You Like This Project

Star the repository and feel free to contribute.
🎉 Your README Is Now Professional

This README:

Explains architecture clearly

Shows technical depth

Sounds senior-level

Looks deployable

Is portfolio-ready