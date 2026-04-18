from .run_python_file import schema_run_python_file, run_python_file
from .write_file import schema_write_file, write_file
from .get_file_content import schema_get_file_content, get_file_content
from .get_files_info import schema_get_files_info, get_files_info
from google.genai.types import Tool, FunctionCall, Content, Part


def setup_tool() -> Tool:
    return Tool(
        function_declarations=[
            schema_get_files_info,
            schema_run_python_file,
            schema_get_file_content,
            schema_write_file,
        ]
    )


function_map = {
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "get_files_info": get_files_info,
    "write_file": write_file,
}


def call_function(function_call: FunctionCall, verbose=False) -> Content:
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_name = function_call.name or ""

    default_failure = Content(
        role="tool",
        parts=[
            Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"},
            )
        ],
    )

    if function_name not in function_map:
        return default_failure

    # TODO: Remind yourself of the working_directory
    args = dict(function_call.args) if function_call.args else {}
    args.update({"working_directory": "calculator"})

    function_result = function_map[function_name](**args)

    return Content(
        role="tool",
        parts=[
            Part.from_function_response(
                name=function_name, response={"result": function_result}
            )
        ],
    )
