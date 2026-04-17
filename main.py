import os
from re import A
from typing import Optional
from prompts import system_prompt
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pathlib import Path
from argparse import ArgumentParser
from functions.call_function import setup_tool, call_function


def parse_args():
    """Setup args and argument parsing"""
    parser = ArgumentParser(description="Chatbot")

    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    return parser.parse_args()


def setup_client() -> genai.Client:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("api key not found in env file.")

    return genai.Client(api_key=api_key)


def prompt_model(
    client: genai.Client,
    messages: list[types.Content],
    available_functions: types.Tool,
) -> types.GenerateContentResponse:
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[available_functions]
        ),
    )
    return resp


def display(prompt: str, response: types.GenerateContentResponse, verbose: bool):
    metadata = response.usage_metadata
    if verbose:
        print("User prompt: ", prompt)
        print("Prompt tokens: ", metadata.prompt_token_count)
        print("Response tokens: ", metadata.candidates_token_count)

    function_calls = response.function_calls
    if not function_calls:
        print(response.text)
        return

    for function_call in function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call)
        if not function_call_result.parts:
            raise Exception("Error: Parts is not returned from call_function")

        if len(function_call_result.parts) == 0:
            raise Exception("Error: Parts len is 0 from returned call_function")

        if function_call_result.parts[0].function_response is None:
            raise Exception("Error: Function_response is None on function_call_result")

        print(f"-> {function_call_result.parts[0].function_response.response}")


## Begins
args = parse_args()
debug_file = Path(Path.home() / "Code" / "ai_agent" / "debug.json")
client = setup_client()
## Var init
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
available_functions = setup_tool()

response = prompt_model(client, messages, available_functions)
display(args.user_prompt, response, args.verbose)

exit()
