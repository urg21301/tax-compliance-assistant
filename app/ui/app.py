import requests
import streamlit as st

st.set_page_config(
    page_title="Tax Compliance Assistant",
    page_icon="📄",
)

st.title("📄 Tax Compliance Assistant")

question = st.text_input(
    "Ask your tax question"
)

if st.button("Ask"):

    if question.strip():

        response = requests.post(
            "http://127.0.0.1:8000/ask",
            json={
                "question": question
            }
        )

        data = response.json()

        st.subheader("Answer")

        st.write(data["answer"])

        st.subheader("Sources")

        for source in data["sources"]:

            st.write(
                f"- {source['document']} (Page {source['page']})"
            )