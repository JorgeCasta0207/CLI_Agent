import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types




def main():
    print("Hello from py-agent-project!\n")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API Key Missing.")

    client = genai.Client(api_key=api_key)

  
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output") # For information on current chat (Prompt, Usage, Tokens, etc.)


    # Storing our argument is when we then use it in our contents
    args = parser.parse_args()

    # Storing user's message (Early start for continued Chatbot converstaion)
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=messages
    )

    if response.usage_metadata is None:
        raise RuntimeError("Failed API Request")
    else:
        usage = response.usage_metadata
    
    # # For information on current chat (Prompt, Usage, Tokens, etc.)
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {usage.prompt_token_count}")
        print(f"Response tokens: {usage.candidates_token_count}")    

    print(f"{response.text}\n")


if __name__ == "__main__":
    main()
