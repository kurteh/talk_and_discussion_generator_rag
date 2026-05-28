def retrieve(query: str):
    return [
        "This is a fake document about " + query,
        "Another supporting context for " + query
    ]


def generate(query: str, docs: list[str]):
    context = "\n".join(docs)

    return f"""
Question: {query}

Context:
{context}

Answer:
This is a placeholder response based on retrieved context.
"""