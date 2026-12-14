
from google import genai

client = genai.Client()

# Create a conversation
chat = client.chats.create(
    model="gemini-3.5-flash-lite"
)

# First message
response1 = chat.send_message(
    "My name is Nisha. I am learning Python."
)

print("AI:", response1.text)

# Second message
response2 = chat.send_message(
    "What programming language am I learning?"
)

print("AI:", response2.text)
