import os
import argparse
from dotenv import load_dotenv
from google import genai



def main():
    print("Hello from py-agent-project!\n")

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("API Key Missing.")

    client = genai.Client(api_key=api_key)


    # Hard coded test prompt
    # prompt_text = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
  
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User Prompt")
    
    # Stroing our argument is when we then use it in our contents
    args = parser.parse_args()
    

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=args.user_prompt
    )

    if response.usage_metadata is None:
        raise RuntimeError("Failed API Request")
    else:
        usage = response.usage_metadata


    print(f"Prompt tokens: {usage.prompt_token_count}")
    print(f"Response tokens: {usage.candidates_token_count}")


    print(f"{response.text}\n")


if __name__ == "__main__":
    main()
