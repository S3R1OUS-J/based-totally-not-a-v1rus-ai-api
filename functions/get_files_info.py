import os
from functions.config import MAX_CHARS
from google.genai import types

def get_files_info(working_directory, directory="."):
    absolute_path = os.path.join(working_directory, directory)
    absolute_path = os.path.abspath(absolute_path)
    absolute_working_dir = os.path.abspath(working_directory)
    display_dir_name = directory
    if directory == ".":
        display_dir_name = "current"
    if not absolute_path.startswith(absolute_working_dir) == True:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(absolute_path) == True:
        return f'Error: "{directory}" is not a directory'
    return_list = []
    header = f"Result for '{display_dir_name}' directory:\n"
    for item in os.listdir(absolute_path):
        item_path = os.path.join(absolute_path, item)
        file_size = os.path.getsize(item_path)
        is_dir = os.path.isdir(item_path)
        formatted_string = f"- {item}: file_size={file_size} bytes, is_dir={is_dir}"
        return_list.append(formatted_string)
    new_return_list = '\n'.join(return_list)
    full_list = header + new_return_list
    return full_list

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
