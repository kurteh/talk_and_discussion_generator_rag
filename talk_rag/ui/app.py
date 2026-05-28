import streamlit as st

from talk_rag.rag.pipeline import run_rag


st.set_page_config(
    page_title="Talk and Discussion Generator",
    page_icon="📖",
    layout="centered",
)



st.markdown(
    """
    <div style="
        font-size: 24px;
        font-weight: bold;
        color: black;
        padding-bottom: 1.5rem;
        line-height: 1.5;
    ">
    “An AI companion is only a mathematical algorithm. It does not like you.
    It does not care about you. It really does not know if you exist or not.
    ... Please do not let this technology entice you to become an object
    [to be acted upon].”
    <br><br>
    — Elder David A. Bednar
    </div>
    """,
    unsafe_allow_html=True,
)


st.title("Talk and Discussion Generator")

st.write(
    "Generate talks and discussion plans grounded in General Conference talks."
)



with st.form("generation_form"):

    topic = st.text_input(
        "What topic do you want to make a talk or a discussion plan about?"
    )

    content_type = st.radio(
        "Do you want to write a talk or a discussion plan?",
        ["Talk", "Discussion Plan"],
    )

    audience = st.radio(
        "Who is this for?",
        [
            "Elder's Quorum",
            "Relief Society",
            "Youth",
            "Primary",
        ],
    )

    submitted = st.form_submit_button("Generate")


if submitted and topic:

    with st.spinner("Generating..."):

        response_text, documents, metadatas = run_rag(
            query=topic,
            content_type=content_type,
            audience=audience,
        )

    st.divider()

    st.subheader("Generated Response")

    st.write(response_text)

    st.divider()

    with st.expander("Retrieved Sources"):

        for i, (doc, meta) in enumerate(
            zip(documents, metadatas),
            start=1,
        ):

            st.markdown(
                f"""
### Source {i}

**Speaker:** {meta.get('speaker', 'Unknown')}  
**Title:** {meta.get('title', 'Untitled')}  
**Year:** {meta.get('year', 'Unknown')}  
"""
            )

            st.write(doc)

            st.divider()

elif submitted:

    st.warning("Please enter a topic.")