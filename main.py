import sys
sys.path.insert(0, "../functions")

import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("API key AWOL")

    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    result = client.models.generate_content(model="gemini-2.5-flash", contents=messages, 
                                            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

    if result.usage_metadata == None:
        raise RuntimeError("No usage metadata! Possible API issue.")
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {result.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {result.usage_metadata.candidates_token_count}")
    if result.function_calls != None:
        for fc in result.function_calls:
            print(f"Calling function: {fc.name}({fc.args})")
    else:
        print("Response:")
        print(result.text)


if __name__ == "__main__":
    main()
