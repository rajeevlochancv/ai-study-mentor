import streamlit as st
import requests

st.title("AI Study Mentor")

question = st.text_input(
    "Ask your question"
)

if st.button("Submit"):

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={
            "question": question
        }
    )

    st.write("Status Code:", response.status_code)

    st.write("Raw Response:")
    st.write(response.text)

    if response.status_code == 200:
        answer = response.json()

        st.write(
            answer["answer"]
        )
    else:
        st.error(
            f"API Error: {response.status_code}"
        )