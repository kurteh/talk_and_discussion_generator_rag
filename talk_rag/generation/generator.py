import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate(
    query: str,
    rag_context: str,
    content_type: str,
    audience: str,
):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a faithful Latter-day Saint teacher. "
                    "Create doctrinally grounded and meaningful talk or discussion. "
                    "Keep the response concise but thoughtful. "
                    "Use at least one provided source when possible. "
                    "Answer using the provided context."
                )
            },
            {
                "role": "user",
                "content": f"""
Context:
{rag_context}

Task:
Generate a meaningful and doctrinally grounded {content_type}
about:
{query}

Audience:
{audience}
"""
            }
        ],
        temperature=1.0,
        max_tokens=1200,
    )

    return response.choices[0].message.content