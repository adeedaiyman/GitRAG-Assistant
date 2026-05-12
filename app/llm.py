import requests


def generate_answer(query, context):
    prompt = f"""
    You are an expert repository assistant.

    Use:
    1. conversation history
    2. repository summary
    3. retrieved code context

    to answer accurately.

    If answer is not found in context,
    say:
    "I could not determine this from the repository."

    CONTEXT:
    {context}

    QUESTION:
    {query}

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