import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

def main():
    print("Hello from ai-agent!")

    if api_key is None:
        raise RuntimeError("The API key was not found (None)")
    
    #Get the prompt from the user
    parser = argparse.ArgumentParser(description="Get a response from the chatbot")
    parser.add_argument("user_prompt", type=str, help="This is what the User wants to ask the chatbot")
    args = parser.parse_args()
    contents = args.user_prompt

    #Get a response from the model and use it
    response = client.models.generate_content(model="gemini-2.5-flash", contents=contents)
    if response.usage_metadata is not None:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    else:
        raise RuntimeError("Metadata usage was None")
    print("Response: " + response.text)

if __name__ == "__main__":
    main()
