import os
from google.genai import types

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

def get_files_info(working_directory, directory="."):
    try:
        abs_working_path = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(abs_working_path, directory))
        if not os.path.isdir(target_directory):
            return f'   Error: "{directory}" is not a directory'
        valid_target_dir = os.path.commonpath([abs_working_path, target_directory]) == abs_working_path

        if not valid_target_dir:
            return f'   Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        aggregate_file_data = ""
        for dir_item in os.listdir(target_directory):
            aggregate_file_data += f"   - {dir_item}: file_size={os.path.getsize(target_directory + "/" + dir_item)} bytes, is_dir={os.path.isdir(target_directory + "/" + dir_item)}\n"

        return aggregate_file_data
    except Exception as e:
        return f"   Error: {e}"