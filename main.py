import os, argparse
from dotenv import load_dotenv
from google import genai





def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found")
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=args.user_prompt
    )
    token_usage = response.usage_metadata
    
    if token_usage is not None:
        print(f"Prompt tokens: {token_usage.prompt_token_count}")
        print(f"Response tokens: {token_usage.candidates_token_count}")
    else:
        raise RuntimeError("usage_metadata in none, API request likely failed")
    
    print(response.text)

if __name__ == "__main__":
    main()
