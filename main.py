from google import genai 
import os
from dotenv import load_dotenv
import sys
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def main():
    verbose = "--verbose" in sys.argv
    args = []
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            args.append(arg)
    if len(args) == 0:
            print("Error: no prompt provided")
            sys.exit(1)
    user_prompt =" ".join(args)
    if verbose:
        print(f"User prompt: {user_prompt}")
    messages =[
     types.Content(role="user", parts=[types.Part(text=user_prompt)])
     ]
    response = client.models.generate_content(
        model = "gemini-2.0-flash-001",
        contents = messages,
    )
    print(response.text)
    prompt_token = response.usage_metadata.prompt_token_count
    candidates_token = response.usage_metadata.candidates_token_count
    if verbose:
        print(f"Prompt tokens: {prompt_token} \n Response tokens: {candidates_token}")

if __name__ == "__main__":
    main()

