import os
import functions.config
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)            #os.path.abspath(): Get an absolute path from a relative path

    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):                  #.startswith(): Check if a string starts with a substring    
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):        
        return f'Error: File note found or is not a regular file: "{file_path}"'           #os.path.isfile(): Check if a path is a file
    
    MAX_CHARS = functions.config.SIZE_LIMIT

    try:               
        # read the file
        with open(target_file, "r") as f:
            # return its contents as a string
            str_file_contents = f.read(MAX_CHARS)

        # if too large, truncate and append this string
        if len(str_file_contents) >= MAX_CHARS:
            str_truncated = f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            str_file_contents += str_truncated

        return str_file_contents

    except Exception as e:
        return f"Error: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the contents of a specific file, limited to a specified maximum number of characters, constrained to the working directory. file_path is relative to the project root, e.g. 'calculator/pkg/calculator.py'",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path and filename of the file from which the data is to be read.",                
            ),
        },
        required={"file_path"}
    ),
)    