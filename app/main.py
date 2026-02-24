from fastapi import FastAPI
from app.llm import ask_llm
from app.repo_manager import clone_repo, scan_repo_files
from app.vector_store import (
    add_repo_documents,
    search_repo,
    add_resume_documents,
    search_resume,
)

app = FastAPI()

# ===============================
# In-memory session store
# ===============================
# Structure:
# {
#   user_id: {
#       "active_repo": "repo_name"
#   }
# }
USER_SESSIONS = {}


# ===============================
# HOME
# ===============================

@app.get("/")
def home():
    return {"message": "CodeMentor Multi-User Agent running"}


# ===============================
# INGEST REPOSITORY (PER USER)
# ===============================

@app.post("/ingest_repo")
def ingest_repo(repo_url: str, user_id: str):
    repo_path = clone_repo(repo_url)
    files = scan_repo_files(repo_path)

    repo_name = repo_path.split("\\")[-1]

    # Store active repo per user
    USER_SESSIONS[user_id] = {
        "active_repo": repo_name
    }

    for file in files:
        try:
            with open(file, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
                add_repo_documents(content, repo_name)
        except:
            continue

    return {
        "repo_name": repo_name,
        "user_id": user_id,
        "status": "Repository ingested successfully"
    }


# ===============================
# INGEST RESUME (PER USER)
# ===============================

@app.post("/ingest_resume")
def ingest_resume(resume_text: str, user_id: str):
    add_resume_documents(resume_text, user_id)

    return {
        "user_id": user_id,
        "status": "Resume ingested successfully"
    }


# ===============================
# AGENT (MULTI CONTEXT + MULTI USER)
# ===============================

@app.get("/agent")
def agent(query: str, user_id: str):

    query_lower = query.lower()

    # ----------------------------
    # RESUME ROUTING
    # ----------------------------
    if any(word in query_lower for word in [
        "resume", "cv", "skills", "experience",
        "improve", "rate", "strength", "weakness"
    ]):
        resume_context = search_resume(query, user_id)

        if resume_context.strip():
            final_prompt = f"""
You are a professional resume reviewer.

Resume Content:
{resume_context}

User Question:
{query}

Provide structured, helpful feedback.
"""
            return {"answer": ask_llm(final_prompt)}

    # ----------------------------
    # REPO ROUTING
    # ----------------------------
    if user_id in USER_SESSIONS:
        repo_name = USER_SESSIONS[user_id]["active_repo"]
        repo_context = search_repo(query, repo_name)

        if repo_context.strip():
            final_prompt = f"""
You are a senior software architect.

Repository Context:
{repo_context}

User Question:
{query}

Provide a clear explanation.
"""
            return {"answer": ask_llm(final_prompt)}

    # ----------------------------
    # GENERAL FALLBACK
    # ----------------------------
    return {"answer": ask_llm(query)}