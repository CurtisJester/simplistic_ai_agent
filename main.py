from config.prompts import system_prompt
from google import genai
from google.genai import types
from functions.call_function import setup_tool, call_function

# Non project import
from argparse import ArgumentParser
from dotenv import load_dotenv
from time import sleep
import os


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
    func_list: types.Tool,
) -> types.GenerateContentResponse:
    resp = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[func_list]
        ),
    )
    return resp


def display(prompt: str, response: types.GenerateContentResponse, verbose: bool):

    function_calls = response.function_calls
    if not function_calls:
        print(response.text)
        return

    ## Refactor area


def perform_function_call():
    pass


##################
def agentic_loop():

    ## Begins
    args = parse_args()
    user_prompt = args.user_prompt
    verbose = args.verbose

    ## Var init
    available_functions = setup_tool()
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]
    client = setup_client()

    ## Loops
    for _ in range(20):
        response = prompt_model(client, messages, available_functions)

        candidates = response.candidates
        if not candidates:
            raise Exception("Error: Candidates from response is None")

        for candidate in candidates:
            messages.append(candidate.content)

        metadata = response.usage_metadata
        function_calls = response.function_calls

        if verbose:
            print("User prompt: ", user_prompt)
            print("Prompt tokens: ", metadata.prompt_token_count)
            print("Response tokens: ", metadata.candidates_token_count)

        ## EXIT FUNC WHEN NO FUNC_CALLS
        if not function_calls:
            print(response.text)
            return

        functions_responses = []
        for function_call in function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
            function_call_result = call_function(function_call)
            if not function_call_result.parts:
                raise Exception("Error: Parts is not returned from call_function")

            if len(function_call_result.parts) == 0:
                raise Exception("Error: Parts len is 0 from returned call_function")

            if function_call_result.parts[0].function_response is None:
                raise Exception(
                    "Error: Function_response is None on function_call_result"
                )

            response = function_call_result.parts[0].function_response.response

            functions_responses.append(function_call_result.parts[0])
            # print(f"-> {response}")

        messages.append(types.Content(role="user", parts=functions_responses))
        # Rate limiting tool
        print("sleeping", end="")
        for _ in range(20):
            print(".", end="")
            sleep(1)
        print("")
    ## Error if below executes
    print(
        "The model has iterated on this more than 20 times, so we are exiting in error..."
    )
    exit(1)


if __name__ == "__main__":
    agentic_loop()
    exit()
