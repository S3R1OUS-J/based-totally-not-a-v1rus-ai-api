import os

import subprocess

from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    target_path = os.path.abspath(os.path.join(abs_working_dir, file_path))
    if not target_path.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if os.path.exists(target_path) == False:
        return f'Error: File "{file_path}" not found.'
    if not target_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        command = ["python", file_path] + args
        result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30
        )
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    if not result.stdout and not result.stderr:
        return "No output produced."
    else:
        if result.returncode != 0:
            return f'STDOUT:{result.stdout}\nSTDERR:{result.stderr}\nProcess exited with code {result.returncode}'
        else:
            return f'STDOUT:{result.stdout}\nSTDERR:{result.stderr}'

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Will run the specified python file and will capture the output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The function attempts to run the python file dictated by the working directory, if the directory is not given it will return with an error.",
            ),
        },
    ),
)
