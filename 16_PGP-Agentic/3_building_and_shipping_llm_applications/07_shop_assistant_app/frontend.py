# frontend.py - a chat page in Streamlit. It only shows messages; the work happens in the backend.
# Run (after the backend is up):  streamlit run frontend.py      then open http://localhost:8501

import os
import requests
import streamlit as st

# In Docker, docker-compose.yml sets BACKEND_URL to http://backend:8000
BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.title("Shop Assistant")
st.caption("Ask about delivery, returns, refunds, warranty or payments.")

# Step 1: Keep the chat in the session, so it survives each re-run of the page
if "messages" not in st.session_state:
    st.session_state.messages = []

# Step 2: Show the chat so far
for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

# Step 3: A new question -> call the backend -> show the answer and its sources
question = st.chat_input("Type your question")
if question:
    st.chat_message("user").write(question)
    st.session_state.messages.append({"role": "user", "content": question})

    with st.spinner("Thinking..."):
        response = requests.post(f"{BACKEND_URL}/ask", json={"question": question}, timeout=60)
    data = response.json()

    with st.chat_message("assistant"):
        st.write(data["answer"])
        with st.expander("Sources"):
            for source in data["sources"]:
                st.write("- " + source)
    st.session_state.messages.append({"role": "assistant", "content": data["answer"]})
