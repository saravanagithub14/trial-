
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Streamlit page configuration
st.set_page_config(
    page_title="Groq Chatbot",
    page_icon="🤖"
)

st.title("My Groq Chatbot")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Display user message
    st.chat_message("user").write(user_input)

    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get response from Groq
    with st.chat_message("assistant"):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages
        )

        bot_reply = response.choices[0].message.content

        st.write(bot_reply)

    # Add assistant response to history
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })
