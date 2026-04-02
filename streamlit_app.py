import streamlit as st
from groq import Groq

# 🔑 Hardcoded API key (replace with your actual key)
GROQ_API_KEY = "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"

# Create Groq client immediately
client = Groq(api_key=GROQ_API_KEY)

# Show title and description.
st.title("💬 Chatbot")
st.write("This is a simple chatbot that uses Groq's AI models to generate responses.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("What is up?"):

    # Store user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ],
        )

        assistant_message = response.choices[0].message.content

        with st.chat_message("assistant"):
            st.markdown(assistant_message)

        st.session_state.messages.append(
            {"role": "assistant", "content": assistant_message}
        )

    except Exception as e:
        st.error(f"Error: {str(e)}")
        # session state.
        with st.chat_message("assistant"):
            response = st.write_stream(stream)
        st.session_state.messages.append({"role": "assistant", "content": response})
