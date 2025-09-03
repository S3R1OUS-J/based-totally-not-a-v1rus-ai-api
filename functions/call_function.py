from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def call_function(function_call_part, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    available_functions = {
            "get_files_info": get_files_info,
            "get_file_content": get_file_content,
            "write_file": write_file,
            "run_python_file": run_python_file,
        }

    

    function_name = function_call_part.name
    kwargs = dict(function_call_part.args or {})
    kwargs["working_directory"] = "./calculator"

    if function_name == "run_python_file":
        for k in ("directory", "filepath", "file", "path"):
            if k in kwargs and "file_path" not in kwargs:
                kwargs["file_path"] = kwargs.pop(k)
                break
        if "args" in kwargs and isinstance(kwargs["args"], str):
            kwargs["args"] = [kwargs["args"]]
    if function_name == "get_file_content":
        target_key = "file_path"  # adjust if your function uses a different name
        for k in ("directory", "filepath", "file", "path", "filename"):
            if k in kwargs and target_key not in kwargs:
                kwargs[target_key] = kwargs.pop(k)
                break
    if function_name == "write_file" or function_name == "write_file_content":
        for k in ("directory", "filepath", "file", "path", "filename"):
            if k in kwargs and "file_path" not in kwargs:
                kwargs["file_path"] = kwargs.pop(k)
                break
        if "content" not in kwargs:
            return types.Content(
                role="tool",
                parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": "Missing required argument: content"},
                    )
                ],
            )

    func = available_functions.get(function_name)
    if func is None:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    result = func(**kwargs)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )


