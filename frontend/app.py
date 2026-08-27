import requests
import streamlit as st

st.title("🤖 GenAI Agent")

# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask your question...")

if question:
    # Show user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    # Call backend
    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            response = requests.post(
                "http://127.0.0.1:8000/chat",
                json={"question": question}
            )

        if response.status_code == 200:
            answer = response.json()["answer"]
            st.write(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })
        else:
            st.error("Something went wrong.")