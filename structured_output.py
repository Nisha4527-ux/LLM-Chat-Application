
from google import genai
from google.genai import types
import json
import time

client = genai.Client()

for attempt in range(3):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Give details of Python in JSON with name, category and use.",
            config=types.GenerateContentConfig(
                temperature=0.2,
                max_output_tokens=200,
                response_mime_type="application/json"
            )
        )

        data = json.loads(response.text)
        print(json.dumps(data, indent=4))
        break

    except Exception as e:
        print("Attempt:", attempt + 1)
        print("Error:", type(e).__name__)

        if attempt < 2:
            time.sleep(3)
        else:
            print("Please try again later.")
