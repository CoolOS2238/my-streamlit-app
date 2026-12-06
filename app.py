
import streamlit as st
from google import genai
from google.genai import errors, types

st.set_page_config(page_title="Event Assistant", page_icon="🎉")
st.title("Event Assistant")

# Initialize Gemini client
api_key = st.secrets.get("GEMINI_API_KEY")
if not api_key:
    st.error("Missing GEMINI_API_KEY in Streamlit Secrets.")
    st.stop()

client = genai.Client(api_key=api_key)

# Customize these details for your specific event
EVENT_INFO = """
You are a helpful Event Assistant. Answer questions clearly, politely, and concisely.
If the user asks you to draft announcements, schedules, or ideas, write them directly.
Event Details (edit these with your real event info):
- Event Name: Annual Celebration & Reception
- Date & Time: Saturday, 6:00 PM – 10:00 PM
- Venue: Grand Ballroom, Main Convention Center
- Dress Code: Semi-formal / Festive
"""

MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-3.8-flash"]

user_prompt = st.text_input("Ask something about the event:")

if st.button("Send"):
    if not user_prompt.strip():
        st.warning("Please enter a question or prompt first.")
    else:
        with st.spinner("Thinking..."):
            response_text = None
            for model_name in MODELS:
                try:
                    response = client.models.generate_content(
                        model=model_name,
                        contents=user_prompt,
                        config=types.GenerateContentConfig(
                            system_instruction=EVENT_INFO
                        ),
                    )
                    response_text = response.text
                    break
                except errors.ServerError:
                    continue
                except errors.APIError as e:
                    st.error(f"API Error: {e.message}")
                    break

            if response_text:
                st.write(response_text)
            else:
                st.warning("All AI models are temporarily busy. Please click Send again in a few seconds.")
