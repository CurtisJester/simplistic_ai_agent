from os import path, listdir
from google.genai.types import FunctionDeclaration, Schema, Type

schema_get_files_info = FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory and displays the file size and directory status",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "directory": Schema(
                type=Type.STRING,
                description="The directory path to list files from, relative to the working directory (default is the working directory)",
            ),
        },
    ),
)


def get_files_info(working_directory, directory="."):

    if not path.isdir(working_directory):
        return f'Error: "{working_directory} supplied is not a directory, user error."'

    # Validate directory is a subdir
    working_dir_abs = path.abspath(working_directory)
    target_dir = path.normpath(path.join(working_dir_abs, directory))

    if not path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    valid_target_dir = path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    # Valid dir
    dir_contents = ""
    for filename in listdir(target_dir):
        filepath = path.join(target_dir, filename)
        is_dir = True if path.isdir(filepath) else False
        dir_contents += (
            f"- {filename}: file_size={path.getsize(filepath)}, is_dir={is_dir}\n"
        )

    return dir_contents
