import google.generativeai as genai

from app.config import GEMINI_API_KEY, MODEL_NAME

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Load model
model = genai.GenerativeModel(MODEL_NAME)


def ask_gemini(prompt: str) -> str:
    """
    Sends a prompt to Gemini and returns the response.
    """

    response = model.generate_content(prompt)

    return response.text