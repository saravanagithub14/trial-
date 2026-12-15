
import streamlit as st
from groq import Groq

# Page configuration
st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("Groq AI Chatbot")
st.caption("A simple chatbot powered by Groq API")

# Get API key from Streamlit Secrets
client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get response from Groq
    with st.chat_message("assistant"):

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=st.session_state.messages,
            temperature=0.7,
            max_completion_tokens=1024
        )

        bot_reply = response.choices[0].message.content

        st.write(bot_reply)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })
