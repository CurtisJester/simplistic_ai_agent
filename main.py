import os
from typing import Optional
from dotenv import load_dotenv
from google import genai
from google.genai.types import GenerateContentResponse, Content, Part
from json import loads, dumps
from pathlib import Path
from argparse import ArgumentParser
from functions.get_files_info import get_files_info


def parse_args():
    """Setup args and argument parsing"""
    parser = ArgumentParser(description="Chatbot")

    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    return parser.parse_args()


def setup() -> genai.Client:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("api key not found in env file.")

    return genai.Client(http_options={"api_version": "v1"}, api_key=api_key)


def prompt_model(
    client: genai.Client, messages: list[Content]
) -> GenerateContentResponse:
    resp = client.models.generate_content(model="gemini-2.5-flash", contents=messages)
    return resp


def display(prompt: str, response: GenerateContentResponse, verbose: bool):
    metadata = response.usage_metadata
    if verbose:
        print("User prompt: ", prompt)
        print("Prompt tokens: ", metadata.prompt_token_count)
        print("Response tokens: ", metadata.candidates_token_count)
    print("Response:\n", response.text)


## Begins
args = parse_args()
debug_file = Path(Path.home() / "Code" / "ai_agent" / "debug.json")
client = setup()
## Var init
messages = [Content(role="user", parts=[Part(text=args.user_prompt)])]

response = prompt_model(client, messages)
display(args.user_prompt, response, args.verbose)

exit()
