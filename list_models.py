import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
models = client.models.list()

print("Available models:")
for model in models:
    print(f"- {model.name}")