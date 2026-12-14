
from google import genai
import os

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API key not found!")
else:
    try:
        client = genai.Client(api_key=api_key)

        print("Connecting to Gemini...")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Say hello in one sentence."
        )

        print("Gemini response:")
        print(response.text)

    except Exception as e:
        print("Error:", type(e).__name__)
        print(e)
