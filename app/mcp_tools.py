TOOLS = [
    {
        "name": "search_code",
        "description": "Search the repository for relevant code snippets.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query related to the codebase."
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "repo_summary",
        "description": "Provide an overview summary of the current repository.",
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    }
]