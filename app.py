
import streamlit as st
from groq import Groq

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("Groq AI Chatbot")
st.caption("Powered by Groq API | GPT-OSS 20B")


# -------------------------------
# Groq API Configuration
# -------------------------------

client = Groq(
    api_key=st.secrets["GROQ_API_KEY"]
)


# -------------------------------
# Initialize Chat History
# -------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------------
# Clear Chat
# -------------------------------

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# -------------------------------
# Display Previous Messages
# -------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# -------------------------------
# User Input
# -------------------------------

user_input = st.chat_input("Ask me anything...")


if user_input:

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })


    # -------------------------------
    # Get Groq Response
    # -------------------------------

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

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

            except Exception as e:

                st.error(f"Groq API Error: {e}")
