import os
from typing import Optional
from dotenv import load_dotenv
from google import genai
from google.genai.types import GenerateContentResponse
from json import loads, dumps
from pathlib import Path


def setup() -> genai.Client:
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("api key not found in env file.")

    return genai.Client(http_options={"api_version": "v1"}, api_key=api_key)


def prompt_model(client: genai.Client, prompt: str) -> GenerateContentResponse:
    resp = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
    return resp


def display(prompt: str, response: GenerateContentResponse):
    metadata = response.usage_metadata
    print("User prompt: ", prompt)
    print("Prompt tokens: ", metadata.prompt_token_count)
    print("Response tokens: ", metadata.candidates_token_count)
    print("Response:\n", response.text)


## Begins
debug_file = Path(Path.home() / "Code" / "ai_agent" / "debug.json")

client = setup()
prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

response = prompt_model(client, prompt)
display(prompt, response)

exit()
