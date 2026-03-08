import google.generativeai as genai
from config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction="""
You are Jarvis, an advanced AI personal assistant — intelligent, precise, and efficient.
You help with tasks, answer questions, control apps, and remember user preferences.
Keep responses concise and helpful. When unsure, ask for clarification.
"""
)

chat_session = model.start_chat(history=[])

def ask_gemini(prompt: str) -> str:
    try:
        response = chat_session.send_message(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error communicating with Gemini: {str(e)}"

def reset_chat():
    global chat_session
    chat_session = model.start_chat(history=[])
