import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args: list = None):
    try:
        abs_path = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        if os.path.commonpath([abs_path, target_path]) != abs_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        else:
            command = ["python3", target_path]
            if args is not None:
                command.extend(args)
            command_result = subprocess.run(
                command, cwd=abs_path, capture_output=True, text=True, timeout=30
            )
            output_string = ""
            if command_result.returncode != 0:
                output_string += f"Process exited with code {command_result.returncode}"
            elif not command_result.stdout and not command_result.stderr:
                output_string += "No output produced"
            else:
                output_string += "STDOUT: " + command_result.stdout + "\n"
                output_string += "STDERR: " + command_result.stderr + "\n"
            return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Given a python file, run it and present the output along with errors if there are any",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the python file that will be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of arguments to pass to the function",
                items=types.Schema(type=types.Type.STRING),
            ),
        },
        required=["file_path"],
    ),
)
