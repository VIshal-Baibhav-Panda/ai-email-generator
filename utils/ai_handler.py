import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")


def generate_reply(email_text, tone):
    url = "https://openrouter.ai/api/v1/chat/completions"

    prompt = f"""
You are a professional AI email assistant.

Write a {tone} email reply that is clear, polite, and human-like.
Keep it concise and well-structured.

Email:
{email_text}

Reply:
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000",
        "X-Title": "AI Email Generator"
    }

    data = {
        "model": "openrouter/auto",  # ✅ auto-select working model
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)

        # 🔍 DEBUG
        print("Status Code:", response.status_code)
        print("Response:", response.text)

        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        else:
            return f"Error {response.status_code}: Unable to generate reply."

    except Exception as e:
        print("Exception:", str(e))
        return "Something went wrong. Check server logs."