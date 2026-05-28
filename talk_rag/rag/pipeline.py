from talk_rag.retrieval.retriever import retrieve
from talk_rag.generation.generator import generate


def build_context(documents, metadatas):

    context_blocks = []

    for i, (doc, meta) in enumerate(
        zip(documents, metadatas),
        start=1
    ):

        block = f"""
Source {i}
Speaker: {meta.get('speaker')}
Title: {meta.get('title')}
Year: {meta.get('year')}

Content:
{doc}
"""

        context_blocks.append(block.strip())

    separator = "\n\n" + ("-" * 80) + "\n\n"

    return separator.join(context_blocks)



def run_rag(query: str, content_type: str, audience: str):

    documents, metadatas = retrieve(query)

    rag_context = build_context(
        documents,
        metadatas
    )

    response = generate(
        query=query,
        rag_context=rag_context,
        content_type=content_type,
        audience=audience,
    )

    return response, documents, metadatas