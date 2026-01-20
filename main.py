import os
from dotenv import load_dotenv
from google import genai
import time

load_dotenv()

def main():
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    
    # Try multiple models in case one is overloaded
    models_to_try = ['gemini-2.0-flash', 'gemini-2.5-flash', 'gemini-flash-latest']
    
    for model in models_to_try:
        try:
            response = client.models.generate_content(
                model=model,
                contents="Hello! Tell me programming tips for noob."
            )
            print(f"Using model: {model}")
            print(response.text)
            return
        except Exception as e:
            print(f"Model {model} failed: {e}")
            time.sleep(1)  # Brief pause before trying next model
    
    print("All models failed. Try again later.")

if __name__ == "__main__":
    main()