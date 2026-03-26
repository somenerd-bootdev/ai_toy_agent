import os, subprocess, types
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file at the specified file path, passing through any args from the initial parameters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path pointing to the python file to be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="List of args to be passed through when running the python file (default is None)",
                items=types.Schema(type=types.Type.STRING)
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_path = os.path.abspath(working_directory)
        target_item = os.path.normpath(os.path.join(abs_working_path, file_path))

        valid_target_dir = os.path.commonpath([abs_working_path, target_item]) == abs_working_path

        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_item):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        segments = file_path.split(".")
        if len(segments) != 2 or segments[1] != "py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_item]
        if args != None:
            command.extend(args)
        completed_process = subprocess.run(command, cwd=abs_working_path, text=True, timeout=30, stderr=subprocess.PIPE, stdout=subprocess.PIPE)
        result_string = ""

        if completed_process.returncode != 0:
            result_string += "Process exited with code {completed_process.returncode}\n"
        if completed_process.stdout == None or completed_process.stderr == None:
            result_string += "No output produced"
        else:
            result_string += "STDOUT: " + completed_process.stdout + "\nSTDERR: " + completed_process.stderr
        return result_string
    except Exception as e:
        return f"   Error: {e}"