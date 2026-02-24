import os
from git import Repo

REPO_BASE_PATH = "repos"

# Clone repository
def clone_repo(repo_url: str):
    repo_name = repo_url.split("/")[-1].replace(".git", "")
    local_path = os.path.join(REPO_BASE_PATH, repo_name)

    # Create repos folder if not exists
    os.makedirs(REPO_BASE_PATH, exist_ok=True)

    # If repo already cloned, return existing path
    if os.path.exists(local_path):
        return local_path

    # Clone repository
    Repo.clone_from(repo_url, local_path)

    return local_path


# Scan all code files inside repository
def scan_repo_files(repo_path: str):
    code_files = []

    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith((".py", ".js", ".ts", ".java", ".go", ".cpp", ".json", ".md")):
                full_path = os.path.join(root, file)
                code_files.append(full_path)

    return code_files