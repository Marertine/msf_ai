import os
import functions.config
from google.genai import types

def write_file(working_directory, file_path, content):
    abs_working_dir = os.path.abspath(working_directory)            #os.path.abspath(): Get an absolute path from a relative path

    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):                  #.startswith(): Check if a string starts with a substring    
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    #if not os.path.exists(target_file):        
    with open(target_file, "w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'  


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates a new file or overwrites an existing file with supplied content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path and filename of the file to be written.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The data to be written to the file.",
            ),
        },
    ),
)    
