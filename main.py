import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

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
    arg = parser.parse_args()

    user_prompt = arg.user_prompt

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    try:
        model_name = "gemini-2.5-flash"

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model_name, contents=messages)

        response_text = response.text

        if response.usage_metadata is None:
            raise RuntimeError
        message_token_usage = response.usage_metadata.prompt_token_count
        response_token_usage = response.usage_metadata.candidates_token_count

        print(f"User Prompt: {user_prompt}")
        print(f"Prompt tokens: {message_token_usage}")
        print(f"Response tokens: {response_token_usage}")
        print("Response")
        print(response_text)
    except Exception as e:
        print(f"Error occured while sending request to Gemini: {e}")


if __name__ == "__main__":
    main()
