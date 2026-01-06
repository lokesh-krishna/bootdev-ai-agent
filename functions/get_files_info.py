import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(abs_path, directory))

    if not os.path.isdir(target_dir):
        return f"Error: '{target_dir}' is not a directory"

    if os.path.commonpath([abs_path, target_dir]) != abs_path:
        return f"Error: Cannot list '{directory}' as it is outside the permitted working directory"
    else:
        path_contents = os.listdir(target_dir)
        item_list = []
        for element in path_contents:
            item_list.append(
                f"{element}: file_size={os.path.getsize(os.path.join(target_dir, element))}, is_dir={os.path.isdir(os.path.join(target_dir, element))}"
            )
        results_string = "\n".join(item_list)
        return f"{results_string}"


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
