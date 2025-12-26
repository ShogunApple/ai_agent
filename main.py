import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function



def main():

    #Get the prompt from the user
    parser = argparse.ArgumentParser(description="Get a response from the chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("user_prompt", type=str, help="This is what the User wants to ask the chatbot")
    args = parser.parse_args()

    #load the api key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    if api_key is None:
        raise RuntimeError("The API key was not found (None)")

    contents = args.user_prompt
    messages = [types.Content(role="user", parts=[types.Part(text=contents)])]
    if args.verbose:
        print(f"User prompt: {contents}\n")

    #Get a response from the model and use it
    try:
        for i in range(20):
            final_text = generate_content(client, messages, args.verbose)
            if final_text:
                print("Final Response:")
                print(final_text)
                return
        print("Maximum iterations reached")
    except Exception as e:
            print(f"Error: {e}")

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools = [available_functions],
            system_instruction=system_prompt))
    if response.candidates:
        for item in response.candidates:
            messages.append(item.content)
    if response.usage_metadata is None:
        raise RuntimeError("Metadata usage was None")
    elif verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    if not response.function_calls:
        return response.text
    
    #function call part
    function_results = []
    for item in response.function_calls:
        function_call_result = call_function(item)
        if len(function_call_result.parts) == 0:
            raise Exception(".parts is empty")
        elif function_call_result.parts[0].function_response == None:
            raise Exception("first object in .parts is None")
        elif function_call_result.parts[0].function_response.response == None:
            raise Exception("parts.function_response.response is None")
        else:
            function_results.append(function_call_result.parts[0])
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

    #add tool results to a new user message
    messages.append(
        types.Content(
            role="user",
            parts=function_results
        )
    )

    return None

if __name__ == "__main__":
    main()