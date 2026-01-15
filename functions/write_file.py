import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        if os.path.commonpath([abs_path, target_path]) != abs_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else:
            os.makedirs(abs_path, exist_ok=True)
            with open(target_path, "w") as f:
                f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        print(f"Error: {e}")


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write the provided content into the file at the path provided, creating it if it doesn't already exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file where the content will be written",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that will be written into the file path provided",
            ),
        },
        required=["file_path", "content"],
    ),
)
