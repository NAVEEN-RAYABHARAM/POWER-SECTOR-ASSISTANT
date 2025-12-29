import os
import streamlit as st
from google import genai

st.title("⚡ Power Sector Assistant")

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("GOOGLE_API_KEY not set")
    st.stop()

client = genai.Client(api_key=api_key)

if prompt := st.chat_input("Ask a question"):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    st.write(response.text)
