import google.generativeai as genai
from config.settings import GEMINI_MODEL

def extract_value(prompt: str, user_input: str):
    """
    Use Gemini LLM to extract only the key entity from user input.
    Example:
      Prompt: "Extract the person's name."
      Input: "My name is Hemali"
      Output: "Hemali"
    """
    full_prompt = f"{prompt}\nUser said: {user_input}\nAnswer with ONLY the clean value:"
    response = genai.GenerativeModel(GEMINI_MODEL).generate_content(full_prompt)
    return response.text.strip()
