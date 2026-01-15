import os
from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        elif os.path.commonpath([abs_path, target_path]) != abs_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        else:
            with open(target_path, "r") as f:
                file_content = f.read(MAX_CHARS)
                if f.read(1):
                    file_content += (
                        f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                    )
            return file_content
    except Exception as e:
        print(f"Error: {e}")


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Get the contents of the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file whose contents are going to be presented",
            ),
        },
        required=["file_path"],
    ),
)
