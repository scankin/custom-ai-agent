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
    



if __name__ == "__main__":
    main()
