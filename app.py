
import streamlit as st
from google import genai

client = genai.Client()

st.title("AI Chat Application")
st.write("Chat with your AI assistant!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    try:
        chat = client.chats.create(
            model="gemini-3.5-flash-lite",
            history=[
                {
                    "role": "user" if m["role"] == "user" else "model",
                    "parts": [{"text": m["content"]}]
                }
                for m in st.session_state.messages[:-1]
            ]
        )

        response = chat.send_message(user_input)

        st.session_state.messages.append(
            {"role": "assistant", "content": response.text}
        )

        with st.chat_message("assistant"):
            st.write(response.text)

    except Exception as e:
        st.error(f"API error: {type(e).__name__}: {e}")
