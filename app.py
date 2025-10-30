# Install dependencies first (run in terminal)
# pip install groq streamlit python-dotenv

import streamlit as st
import os
from groq import Groq
from langchain_core.prompts import ChatPromptTemplate

# Load API key from environment (recommended)
# You can also hardcode directly: os.environ["GROQ_API_KEY"] = "your_key_here"
from dotenv import load_dotenv
API_KEY = st.secrets["GROQ"]["API_KEY"]

# Initialize Groq client
llm = Groq()

MODEL_NAME = "llama-3.1-8b-instant"  # make sure your API key has access

# Create a prompt template using LangChain
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Respond to the user clearly."),
        ("user", "Question: {question}")
    ]
)

# Streamlit UI
st.title("Nawara V1.turbo")

input_text = st.text_input("Ask a question:")

# Global list to store chat history
chat_history = []

def chat_groq(user_text):
    global chat_history
    
    # Add user message to history
    chat_history.append({"role": "user", "content": user_text})
    
    # Prepare messages for the API including full history
    messages = chat_history.copy()
    
    # Call Groq API
    chat = llm.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        api_key=API_KEY
    )
    
    # Get model response
    response = chat.choices[0].message.content
    
    # Add model response to history
    chat_history.append({"role": "assistant", "content": response})
    
    return response


# Display response
if input_text:
    reply = chat_groq(input_text)
    st.write(reply)
