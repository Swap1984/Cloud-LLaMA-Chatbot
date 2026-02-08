import streamlit as st
import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")
MODEL = "meta-llama/Llama-3.2-1B-Instruct"

st.set_page_config(page_title="Cloud LLaMA Chatbot")
st.title("Cloud LLaMA Chatbot")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("You:")

if not HF_TOKEN:
    st.error("HF_TOKEN is missing. Set it in your environment or .env file.")
    st.stop()

client = InferenceClient(api_key=HF_TOKEN)

if user_input:
    st.session_state.history.append(("You", user_input))

    response = client.chat_completion(
        model=MODEL,
        messages=[{"role": "user", "content": user_input}],
        max_tokens=200,
        temperature=0.7,
    )

    try:
        reply = response.choices[0].message.content
    except Exception:
        reply = str(response)

    st.session_state.history.append(("Bot", reply))

for speaker, msg in st.session_state.history:
    st.markdown(f"**{speaker}:** {msg}")
