import streamlit as st
import ollama
#Ollama allows you to easily download and run these Meta models 
#(and others, like Mistral or Gemma) securely on your own machine without sending your data to the cloud.

st.set_page_config(page_title="Customer Support Chatbot")

st.title("💬 Customer Support Chatbot (Ollama)")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# User input
user_input = st.chat_input("Ask something...")

if user_input:

    # Save user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Call Ollama model
    response = ollama.chat(
        model="llama3",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful customer support assistant. Be polite, short, and clear."
            },
            *st.session_state.messages
        ]
    )

    bot_reply = response["message"]["content"]

    # Save bot message
    st.session_state.messages.append(
        {"role": "assistant", "content": bot_reply}
    )

    with st.chat_message("assistant"):
        st.write(bot_reply)

#A chatbot AI like LLaMA (Large Language Model from Meta) can work without an API key if you run it locally on your own device instead of calling a cloud service.
#Activate virtual environment
# surendrandhashnamurthy@Surendrans-MBP chatbot-project % source venv/bin/activate
#To run this app, use the command: streamlit run src/chatbotAI_ollama.py