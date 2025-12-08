import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from google.genai import Client
import argparse


def main():
    print("Hello from ai-agent!")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()


    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing or empty")
    
    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]

    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages

)
    if args.verbose:
        if response != None:
            print("User prompt: ", args.prompt)
            print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
            print("Response tokens: ", response.usage_metadata.candidates_token_count)

    print(response.text)




if __name__ == "__main__":
    main()




