import os
import requests
from dotenv import load_dotenv

load_dotenv()


def generate_answer(context, question):

    provider = os.getenv("LLM_PROVIDER", "groq")

    prompt = f"""
    You are DocuMind, a document question-answering assistant.

    Answer the question using ONLY the information provided
    in the context.

    If the answer is not available in the context,
    say: "The information is not available in the document."

    Do not use outside knowledge.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    if provider == "groq":

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from .env")

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-oss-20b",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.2,
                "max_tokens": 1024
            },
            timeout=60
        )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]

    elif provider == "ollama":

        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        return response.json()["response"]

    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")
