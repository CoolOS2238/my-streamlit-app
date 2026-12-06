
import streamlit as st
from google import genai

st.title("Event Assistant")

# Reads your API key safely from Streamlit Secrets
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

user_prompt = st.text_input("Ask something about the event:")

if st.button("Send") and user_prompt:
    with st.spinner("Thinking..."):
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=user_prompt,
        )
        st.write(response.text)
