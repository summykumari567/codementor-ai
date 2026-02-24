from app.vector_store import search_code


def tool_search_code(query: str, repo_name: str):
    results = search_code(query, repo_name)

    if not results["documents"]:
        return "No relevant code found."

    documents = results["documents"][0]
    context = "\n\n".join(documents[:5])

    return context


def tool_repo_summary(repo_name: str):
    return f"Repository '{repo_name}' is currently active. You can search code, explain architecture, or analyze modules."