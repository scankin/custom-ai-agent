import os
from dotenv import load_dotenv
from google import genai

def main():
    try:
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        if api_key is None:
            raise RuntimeError
    except Exception as e:
        print(f"Error occured when loading environment variables: {e}")

    try:
        model_name = "gemini-2.5-flash"
        message = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(model=model_name, contents=message)

        response_text = response.text

        if response.usage_metadata is None:
            raise RuntimeError
        message_token_usage = response.usage_metadata.prompt_token_count
        response_token_usage = response.usage_metadata.candidates_token_count

        print(f"User Prompt: {message}")
        print(f"Prompt tokens: {message_token_usage}")
        print(f"Response tokens: {response_token_usage}")
        print("Response")
        print(response_text)
    except Exception as e:
        print(f"Error occured while sending request to Gemini: {e}")


if __name__ == "__main__":
    main()
