# Google import
from google import genai
from google.genai import types, errors

# Local code import
from config.prompts import system_prompt
from config.config import MODEL
from functions.call_function import setup_tool, call_function

# Non project import
from argparse import ArgumentParser
from dotenv import load_dotenv
from time import sleep
import os


def parse_args():
    """
    Setup args and argument parsing.
    Returns the parsed arguments object.
    Parameters:
        user_prompt (str): The initial prompt the user passed in.
        verbose (flag): If set (--verbose), the bool signals to print extra information regarding generate content calls.
    Returns:
        args: Access the values of the arguments via args.argument
    """
    parser = ArgumentParser(description="Chatbot")

    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    return parser.parse_args()


def setup_client() -> genai.Client:
    """
    Setup for the genai.Client object. Loads env and passes API Key to generate the Client.
    Returns:
        genai.Client: The setup genai client.
    """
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
    """
    Prompt the model in Client to generate content with the given messages and available function list.
    Parameters:
        client (genai.Client): The setup genai Client object.
        messages (list[Content]): The list of Content objects containing the user prompt and subsequent
            messages that the AI has returned from function calls.
        func_list (Tool): The Tool object containing the Schemas for the functions available to our
            client model.
    Returns:
        GenerateContentResponse: The generated content response object containing the combination of
            model responses and function call results.
    """
    return client.models.generate_content(
        model=MODEL,
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt, tools=[func_list]
        ),
    )


def check_function_call_result(function_call_result: types.Content):
    """
    Performs the necessary checks on the 'parts' section on the function_call_result (Content) object.
    Parameters:
        function_call_result (Content): The Content object carrying the function call result string.
    Returns:
        Nothing returned: Performs checks that raise exceptions. No return values.
    """
    if not function_call_result.parts:
        raise Exception("Error: Parts is not returned from call_function")

    if len(function_call_result.parts) == 0:
        raise Exception("Error: Parts len is 0 from returned call_function")

    if function_call_result.parts[0].function_response is None:
        raise Exception("Error: Function_response is None on function_call_result")
    return


def call_all_functions(function_calls: list[types.FunctionCall]) -> list[types.Content]:
    """
    Call all the functions that the genai has requested.
    Parameters:
        function_calls (list[FunctionCall]): List of FunctionCall objects.
    Returns:
        list[Content]: The list of Content objects containing the function call results.
    """
    functions_responses = []
    for function_call in function_calls:
        # call_function() returns Content object
        function_call_result = call_function(function_call)

        ## Raises exceptions on result issues
        check_function_call_result(function_call_result)

        ## Store the function call result to update messages
        functions_responses.append(function_call_result.parts[0])
    return functions_responses


def sleep_loop():
    """Sleeps for 20 seconds."""
    for i in range(20):
        print("sleeping" + i * ".", end="\r")
        sleep(1)
    print("")


###### START OF MAIN FUNCTION LOOP ############
def agentic_loop():

    ## Setup
    client = setup_client()
    available_functions = setup_tool()

    args = parse_args()
    user_prompt = args.user_prompt
    verbose = args.verbose

    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    ## Maximum of 10 Loops
    for _ in range(10):
        ## Generate Content and catch Errors
        try:
            response = prompt_model(client, messages, available_functions)
        except errors.ClientError as e:
            if 429 == e.code:
                print("Error: Resource exhausted. You are out of free calls for now.")
            else:
                print(f"Error: code: {e.code} is not specifically handled.")
            exit(1)

        ## Candidates check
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

        ## Print the last response; since function calls are completed.
        if not function_calls:
            print(response.text)
            return

        functions_responses = call_all_functions(function_calls)
        messages.append(types.Content(role="user", parts=functions_responses))

        ## Sleep to rate limit our experience
        sleep_loop()

    ## Error if below executes
    print("iterated on this more than 20 times, so we are exiting in error...")
    exit(1)


if __name__ == "__main__":
    agentic_loop()
    exit()
