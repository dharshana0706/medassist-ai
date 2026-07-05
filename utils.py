import os
import re
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# List of emergency terms for local phrase matching
EMERGENCY_PHRASES = [
    r"\bchest\s+pain\b",
    r"\bbreathing\s+difficulty\b",
    r"\bdifficulty\s+breathing\b",
    r"\bshortness\s+of\s+breath\b",
    r"\bunconsciousness\b",
    r"\bunconscious\b",
    r"\bpassed\s+out\b",
    r"\bstroke\s+symptoms\b",
    r"\bstroke\b",
    r"\bsevere\s+bleeding\b",
    r"\bbleeding\s+heavily\b",
    r"\bsuicidal\s+thoughts\b",
    r"\bsuicidal\b",
    r"\bsuicide\b",
    r"\bkill\s+myself\b",
    r"\bwant\s+to\s+die\b"
]

def check_for_emergencies(text: str) -> bool:
    """
    Checks if the user's input text contains any phrases indicative of a medical emergency.
    Returns True if an emergency phrase is detected, False otherwise.
    """
    if not text:
        return False
    
    normalized_text = text.lower().strip()
    for pattern in EMERGENCY_PHRASES:
        if re.search(pattern, normalized_text):
            return True
    return False

def get_api_key(session_key: str = None) -> str:
    """
    Retrieve the Gemini API key. Prioritizes the key provided via user input (session_key),
    falling back to the environment variable.
    """
    if session_key and session_key.strip():
        return session_key.strip()
    return os.getenv("GEMINI_API_KEY", "")

def is_api_configured(session_key: str = None) -> bool:
    """
    Check if a Gemini API key is available.
    """
    return bool(get_api_key(session_key))

def generate_response(system_prompt: str, user_prompt: str, api_key: str = None) -> str:
    """
    Queries the Google Gemini API (gemini-1.5-flash) with a system prompt and a user prompt.
    Includes error handling for API failures.
    """
    key = get_api_key(api_key)
    if not key:
        return "❌ API Key not configured. Please add it to your `.env` file or enter it in the sidebar."

    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=system_prompt
        )
        response = model.generate_content(user_prompt)
        return response.text
    except Exception as e:
        return f"❌ Error communicating with Gemini API: {str(e)}"

def get_chatbot_history_response(system_prompt: str, chat_history: list, user_message: str, api_key: str = None) -> str:
    """
    Queries the Google Gemini API while maintaining conversation history.
    `chat_history` is a list of dicts: [{'role': 'user'|'model', 'parts': [text]}]
    """
    key = get_api_key(api_key)
    if not key:
        return "❌ API Key not configured. Please add it to your `.env` file or enter it in the sidebar."

    try:
        genai.configure(api_key=key)
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=system_prompt
        )
        
        # Convert streamlit session history format to Gemini format
        formatted_history = []
        for msg in chat_history:
            formatted_history.append({
                "role": "user" if msg["role"] == "user" else "model",
                "parts": [msg["content"]]
            })
            
        chat = model.start_chat(history=formatted_history)
        response = chat.send_message(user_message)
        return response.text
    except Exception as e:
        return f"❌ Error communicating with Gemini API: {str(e)}"
