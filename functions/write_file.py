import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the provided content to a file at the specified file path.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
        },
    ),
)

def write_file(working_directory, file_path, content):
    try:
        abs_working_path = os.path.abspath(working_directory)
        target_item = os.path.normpath(os.path.join(abs_working_path, file_path))

        if os.path.isdir(target_item):
            f'Error: Cannot write to "{file_path}" as it is a directory'
        valid_target_dir = os.path.commonpath([abs_working_path, target_item]) == abs_working_path

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        os.makedirs(os.path.dirname(target_item), exist_ok=True)
            
        chars_written = 0
        with open(target_item, "w") as f:
            chars_written = f.write(content)
        if chars_written > 0:
            print(f'Successfully wrote to "{file_path}" ({len(content)} characters written)')
    except Exception as e:
        return f"   Error: {e}"