import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)            #os.path.abspath(): Get an absolute path from a relative path

    target_file = os.path.abspath(os.path.join(working_directory, file_path))

    if not target_file.startswith(abs_working_dir):                  #.startswith(): Check if a string starts with a substring    
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.exists(target_file):        
        return f'Error: File "{file_path}" not found.'

    if not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    #Build the minimum possible command list 
    cmd = ["python", target_file]
    #Add in any passed in args
    cmd.extend(args)

    try:
        completed_process = subprocess.run(cmd, timeout=30, capture_output=True, cwd=abs_working_dir)        
        #subprocess.run
        #30s timeout
        #set working directory
        #pass args
        
        if not completed_process.stdout and not completed_process.stderr:
            # if no output, return "No output produced"
            return "No output produced"
        else:
            #return string from completed_process properties for 
            #    STDOUT:
            #    STDERR:
            str_out = f"STDOUT: {completed_process.stdout}"
            str_err = f"STDERR: {completed_process.stderr}"

            str_return_code = ""
            if completed_process.returncode != 0:
                # exit with non-zero include "Process exited with code X"
                str_return_code = f"process exited with code {completed_process.check_returncode}"                
        
            return f"{str_out}\n{str_err}\n{str_return_code}"
        
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute a Python file with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path and filename of the file to be run.",                
            ),
            "args": types.Schema(
                type=types.Type.STRING,
                description="The optional parameters being passed to the file to be run.",                
            ),
        },
    ),
)    