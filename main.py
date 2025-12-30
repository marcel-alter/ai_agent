import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from google.genai import Client
import argparse
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from call_function import call_function
from functions.config import MAX_ITERS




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



    available_functions = types.Tool(
        function_declarations=[schema_get_files_info, schema_get_file_content, schema_write_file, schema_run_python_file],)
    


    count = 0
    while True:
        parts_list = []

        response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt)
        )

        try:
            if args.verbose and count == 0:
                if response != None:
                    print("User prompt: ", args.prompt)
                    print("Prompt tokens: ", response.usage_metadata.prompt_token_count)
                    print("Response tokens: ", response.usage_metadata.candidates_token_count)
        except Exception as e:
            print(f"Error in None response: {e}")


        for canditate in response.candidates:
            if canditate:
                #print(canditate.content,"THIS IS canditate.content !!!!!!!!!!")
                #print(response.text, "THIS IS RESPONSE TEXT !!!!!!!")
                messages.append(canditate.content)

        try:
            if response.function_calls:
                for function_call_part in response.function_calls:
                    result = call_function(function_call_part, verbose=args.verbose)
                    if result.parts[0].function_response.response:
                        parts_list.append(result.parts[0])
                        if args.verbose:
                            print(f"-> {result.parts[0].function_response.response}")
                    else:
                        raise Exception("fatal Error: parts[0] = None")                    
        except Exception as e:
            print(f"Error in != None response: {e}")

        count += 1
        if response.function_calls:
            messages.append(types.Content(role="user", parts=parts_list))
        if (not response.function_calls and response.text):
            print("Final response:\n", response.text)
            break
        if count >= MAX_ITERS:
            print("! max iterations count !")
            print("Final response:\n", response.text)
            break


if __name__ == "__main__":
    main()




