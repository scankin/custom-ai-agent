import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions import get_files_info

def agent_interaction(model_name="gemini-2.5-flash", user_input=str, verbose=bool, api_key=str):
    try:
        messages = [types.Content(role="user", parts=[types.Part(text=user_input)])]
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model_name, contents=messages)

        response_text = response.text

        if response.usage_metadata is None:
            raise RuntimeError
        message_token_usage = response.usage_metadata.prompt_token_count
        response_token_usage = response.usage_metadata.candidates_token_count

        if verbose:
            print(f"User prompt: {user_input}")
            print(f"Prompt tokens: {message_token_usage}")
            print(f"Response tokens: {response_token_usage}")
        print(response_text)
    except Exception as e:
        print(f"Error occured while sending request to Gemini: {e}")

def main():
    try:
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        if api_key is None:
            raise RuntimeError
    except Exception as e:
        print(f"Error occured when loading environment variables: {e}")

    parser = argparse.ArgumentParser(description="Argument Parser for Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt for the chatbot.")
    parser.add_argument("--verbose", action="store_true", help="Verbose output flag")
    args = parser.parse_args()

    agent_interaction(user_input=args.user_prompt, verbose=args.verbose, api_key=api_key)


if __name__ == "__main__":
    main()
