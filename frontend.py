import streamlit as st
import requests
import uuid
import os

# ===============================
# CONFIG
# ===============================

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="CodeMentor AI", layout="wide")

st.title("🚀 CodeMentor AI")
st.caption("Multi-User AI Agent (Repo + Resume + General)")

# ===============================
# USER SESSION
# ===============================

if "user_id" not in st.session_state:
    st.session_state.user_id = str(uuid.uuid4())

# ===============================
# SIDEBAR
# ===============================

st.sidebar.header("📂 Repository")

repo_url = st.sidebar.text_input("GitHub Repo URL")

if st.sidebar.button("Ingest Repository"):
    response = requests.post(
        f"{API_URL}/ingest_repo",
        params={
            "repo_url": repo_url,
            "user_id": st.session_state.user_id
        }
    )

    if response.status_code == 200:
        st.sidebar.success("Repository ingested successfully!")
    else:
        st.sidebar.error("Failed to ingest repository.")

st.sidebar.header("📄 Resume")

resume_text = st.sidebar.text_area("Paste Resume Text Here")

if st.sidebar.button("Ingest Resume"):
    response = requests.post(
        f"{API_URL}/ingest_resume",
        params={
            "resume_text": resume_text,
            "user_id": st.session_state.user_id
        }
    )

    if response.status_code == 200:
        st.sidebar.success("Resume ingested successfully!")
    else:
        st.sidebar.error("Failed to ingest resume.")

# ===============================
# CHAT
# ===============================

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask something..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response_container = st.empty()

        try:
            response = requests.get(
                f"{API_URL}/agent",
                params={
                    "query": prompt,
                    "user_id": st.session_state.user_id
                }
            )

            if response.status_code == 200:
                answer = response.json().get("answer", "No response.")
            else:
                answer = "Error from backend."

        except Exception as e:
            answer = f"Error: {str(e)}"

        response_container.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})