from os import path
from config.config import MAX_READ_CHARS
from google.genai.types import FunctionDeclaration, Schema, Type

schema_get_file_content = FunctionDeclaration(
    name="get_file_content",
    description="Gets the contents of the file at file_path",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The file_path to open for reading",
            ),
        },
    ),
)


def get_file_content(working_directory, file_path):
    if not path.isdir(working_directory):
        return f'Error: "{working_directory} supplied is not a direcotry, user error."'

    # Validate directory is a subdir
    working_dir_abs = path.abspath(working_directory)
    target_filepath = path.normpath(path.join(working_dir_abs, file_path))

    # Validate is file
    if not path.isfile(target_filepath):
        return f'Error: File not found or is not a regular file: "{target_filepath}"'

    valid_target_dir = (
        path.commonpath([working_dir_abs, target_filepath]) == working_dir_abs
    )

    if not valid_target_dir:
        return f'Error: Cannot read "{target_filepath}" as it is outside the permitted working directory'

    # Valid file
    with open(target_filepath, "r") as in_f:
        contents = in_f.read(MAX_READ_CHARS)
    return contents
