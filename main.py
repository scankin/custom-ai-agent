import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types
from constants import system_prompt
from helpers import call_functions

# Function to handle interaction with defined agent
def agent_interaction(model_name="gemini-2.5-flash", user_input=str, api_key=str) -> dict:
    try:
        messages = [types.Content(role="user", parts=[types.Part(text=user_input)])]
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=model_name, 
            contents=messages,
            config=types.GenerateContentConfig(tools=[call_functions.available_functions], system_instruction=system_prompt, temperature=0)
        )
        
        # Getting the response from the agent
        response_text = response.text
        function_calls = response.function_calls

        if response.usage_metadata is None:
            raise RuntimeError
        
        # Get the token usage met
        message_token_usage = response.usage_metadata.prompt_token_count
        response_token_usage = response.usage_metadata.candidates_token_count
        
        response_dict = {
            "response_text": response_text,
            "user_input": user_input,
            "message_token_usage": message_token_usage,
            "response_token_usage": response_token_usage,
            "function_calls": function_calls
        }

        return response_dict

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

    agent_response = agent_interaction(user_input=args.user_prompt, api_key=api_key)
    
    if args.verbose:
        print(f"User Input: {agent_response.get("user_input")}")
        print(f"User Message Token Usage: {agent_response.get("message_token_usage")}")
        print(f"Response Message Token Usage: {agent_response.get("message_token_usage")}")

    print(agent_response.get("response_text"))
    if agent_response.get("function_calls") != None:
        for call in agent_response.get("function_calls"):
            print(f"Calling function: {call.name}({call.args})")

if __name__ == "__main__":
    main()
