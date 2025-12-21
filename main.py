import os
from dotenv import load_dotenv
from google import genai
from python import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-agent!")

    if api_key is None:
        raise RuntimeError("The API key was not found (None)")
    
    #Get a response from the model and use it
    response = client.models.generate_content(model="gemini-2.5-flash", contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.")
    if response.usage_metadata is not None:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else:
        raise RuntimeError("Metadata usage was None")
    print("Response: " + response.text)

if __name__ == "__main__":
    main()
