import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def review_code(code):
    prompt = f"""
    Review the following code.
    Find bugs, suggest improvements, explain the issues, and provide corrected code.

    Code:
    {code}
    """

    response = model.generate_content(prompt)
    return response.text