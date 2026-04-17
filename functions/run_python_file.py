from os import path
from subprocess import TimeoutExpired, run
from google.genai.types import FunctionDeclaration, Schema, Type


schema_run_python_file = FunctionDeclaration(
    name="run_python_file",
    description="Runs the python file at the file path with the supplied arguments (default is None)",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The file path of the python file to execute.",
            ),
            "args": Schema(
                default=[],
                type=Type.ARRAY,
                description="Array of strings added to Python Execution or None",
                items=Schema(
                    type=Type.STRING, description="An argument for the Python Execution"
                ),
            ),
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    if not path.isdir(working_directory):
        return f'Error: "{working_directory} supplied is not a directory, user error."'

    # Validate directory is a subdir
    working_dir_abs = path.abspath(working_directory)
    target_filepath = path.normpath(path.join(working_dir_abs, file_path))

    if not path.exists(target_filepath) or path.isdir(target_filepath):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    valid_target_dir = (
        path.commonpath([working_dir_abs, target_filepath]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if path.split(target_filepath)[1][-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'

    # Valid file
    command = ["python", target_filepath]
    if args:
        command.extend(args)

    try:
        completed_proc = run(command, capture_output=True, timeout=30.0, text=True)
    except TimeoutExpired:
        return "Error: executing Python file exceeded timeout"
    except Exception as e:
        return f"Error: executing Python file: {e}"

    return_string = ""
    try:
        if completed_proc.returncode != 0:
            return_string += f"Process exited with code {completed_proc.returncode}\n"

        if not completed_proc.stdout and not completed_proc.stderr:
            return_string += "No output produced"
        elif completed_proc.stdout:
            return_string += f"STDOUT: {completed_proc.stdout}"
        else:
            return_string += f"STDERR: {completed_proc.stderr}"
    except KeyError as e:
        return f"Error: KeyError when accessing completed process object: {e}"
    return return_string
