import requests


def generate_answer(query, context):
    prompt = f"""
    You are an AI repository analysis assistant.

    IMPORTANT:
    - Use repository metadata carefully.
    - If repository structure is available, use it directly.
    - Do NOT rely only on README files.
    - Use actual repository file inventory whenever possible.
    - Never hallucinate missing files.

    QUESTION:
    {query}

    CONTEXT:
    {context}

    ANSWER:
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi3:mini",
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]