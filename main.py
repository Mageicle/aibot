import os, argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from call_function import available_functions, call_function
import sys


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found")
    
    client = genai.Client(api_key=api_key)
    
    
    for _ in range(20):
        response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=messages,
        config=types.GenerateContentConfig(
             tools=[available_functions], system_instruction=system_prompt),
    )
        token_usage = response.usage_metadata

        if args.verbose == True:
                if token_usage is not None:
                    print(f"User prompt: {args.user_prompt}")
                    print(f"Prompt tokens: {token_usage.prompt_token_count}")
                    print(f"Response tokens: {token_usage.candidates_token_count}")
                    
                else:
                    raise RuntimeError("usage_metadata in none, API request likely failed")
        
        for candidate in response.candidates:
            messages.append(candidate.content)

        if response.function_calls:
                function_responses = []
                for function_call in response.function_calls:
                    function_call_result = call_function(function_call, verbose=args.verbose)
                    if not function_call_result.parts:
                        raise Exception("empty function call result parts")
                    if function_call_result.parts[0].function_response is None:
                        raise Exception("empty function response")
                    if function_call_result.parts[0].function_response.response is None:
                        raise Exception("empty function response")
                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                    function_responses.append(function_call_result.parts[0])
                messages.append(types.Content(role="user", parts=function_responses))

        else:
                print(response.text)
                break
    else:
        print("Agent reached max iterations without a final response.")
        sys.exit(1)

if __name__ == "__main__":
    main()
