import streamlit as st
from rag.pipeline import retrieve, generate

st.title("Talk Generator RAG (Skeleton)")

query = st.text_input("Ask a question")

if query:
    docs = retrieve(query)
    answer = generate(query, docs)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Retrieved Context")
    st.write(docs)




# import streamlit as st

# # import chromadb
# # from sentence_transformers import SentenceTransformer

# # from dotenv import load_dotenv

# # import os
# # from groq import Groq


# st.markdown(
#     """
#     <div style="
#         font-size: 24px;
#         font-weight: bold;
#         color: black;
#         padding: 1rem 0;
#     ">
#     “An AI companion is only a mathematical algorithm. It does not like you.
#     It does not care about you. It really does not know if you exist or not.
#     ... Please do not let this technology entice you to become an object
#     [to be acted upon].”
#     <br><br>
#     — Elder David A. Bednar
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# topic = st.text_input("What topic do you want to make a talk about?")

# if topic:

#     talk_or_discussion = st.radio(
#         "Do you want to write a talk or a discussion plan?",
#         ["Talk", "Discussion Plan"]
#     )

#     audience = st.radio(
#         "Who is this for? Elder's Quorum, Relief Society, Youth or Primary?",
#         ["Elder's Quorum", "Relief Society", "Youth", "Primary"]
#     )

#     client = chromadb.PersistentClient(
#         path="./chroma_db"
#     )

#     collection = client.get_collection(
#         name="general_conference"
#     )

#     embed_model = SentenceTransformer(
#         "BAAI/bge-small-en-v1.5"
#     )

#     load_dotenv()

#     client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#     query_topic = topic

#     query_embedding = embed_model.encode(
#         [query_topic]
#     ).tolist()

#     results = collection.query(
#         query_embeddings=query_embedding,
#         n_results=5
#     )

#     documents = results["documents"][0]
#     metadatas = results["metadatas"][0]

#     context_blocks = []

#     for i, (doc, meta) in enumerate(
#         zip(documents, metadatas),
#         start=1
#     ):
#         block = f"""
#     Source {i}
#     Speaker: {meta.get('speaker')}
#     Title: {meta.get('title')}
#     Year: {meta.get('year')}

#     Content:
#     {doc}
#     """
        
#         context_blocks.append(block.strip())

#     rag_context = "\n\n" + ("-" * 80) + "\n\n"
#     rag_context = rag_context.join(context_blocks)

#     chat_completion = client.chat.completions.create(
#         model="llama-3.3-70b-versatile",
#         messages=[
#             {
#                 "role": "system",
#                 "content": (
#                     "You are a faithful Latter-Day Saint teacher."
#                     "Make it short and sweet."
#                     "Try to include at least one of the provided sources."
#                     "Answer using the provided context. "
#                 )
#             },
#             {
#                 "role": "user",
#                 "content": f"""
#     Context:
#     {rag_context}

#     Task:
#     Generate a you want to make a meaningful and doctrinally grounded {talk_or_discussion} 
#     about {query_topic} using the above quote. Cater your message for {audience}.
#     """
#             }
#         ],
#         temperature=1.0,
#         max_tokens=1200,
#     )

#     response_text = chat_completion.choices[0].message.content

#     st.write(response_text)