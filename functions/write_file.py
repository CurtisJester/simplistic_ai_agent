from os import path, makedirs
from google.genai.types import FunctionDeclaration, Schema, Type


schema_write_file = FunctionDeclaration(
    name="write_file",
    description="Write the content to the file at the provided path (default is to open existing file and overwrite)",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The file path of the python file to execute.",
            ),
            "content": Schema(
                type=Type.STRING,
                description="The content to write to file",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):
    if not path.isdir(working_directory):
        return f'Error: "{working_directory} supplied is not a directory, user error."'

    # Validate directory is a subdir
    working_dir_abs = path.abspath(working_directory)
    target_filepath = path.normpath(path.join(working_dir_abs, file_path))

    if path.isdir(target_filepath):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    valid_target_dir = (
        path.commonpath([working_dir_abs, target_filepath]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot write "{target_filepath}" as it is outside the permitted working directory'

    # Valid file
    try:
        makedirs(path.split(target_filepath)[0], exist_ok=True)
    except FileExistsError:
        pass  # Pass over the file exists issue
    except Exception as e:
        return f"Error: Uncaught exception during the attempted printing at {target_filepath}: {e}"

    if len(content) == 0:
        return f"Error: Length of content to write to {target_filepath} is 0 Bytes"

    with open(target_filepath, "w") as out_file:
        out_file.write(content)

    return (
        f'Successfully wrote to "{target_filepath}" ({len(content)} characters written)'
    )
