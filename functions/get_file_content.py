import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads content from a file at the specified file path.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        abs_working_path = os.path.abspath(working_directory)
        target_item = os.path.normpath(os.path.join(abs_working_path, file_path))

        if not os.path.isfile(target_item):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        valid_target_dir = os.path.commonpath([abs_working_path, target_item]) == abs_working_path

        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        file_content_string = ""
        with open(target_item, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{target_item}" truncated at {MAX_CHARS} characters]'
   
        return file_content_string
    except Exception as e:
        return f"   Error: {e}"