from google.genai import types
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.run_python_file import run_python_file
from functions.write_file import write_file



def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = dict(function_call_part.args)

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if verbose:
        print(f"Calling function: {function_name}({function_args})")
    else:
        print(f" - Calling function: {function_name}")


    #If the function name is invalid, return a types.Content object that explains the error
    if function_name not in function_map:
        return types.Content(role="tool", parts=[types.Part.from_function_response(name=function_name, response={"error": f"Unknown function: {function_name}"}, ) ], )
    else:
        #Manually add the working_directory argument (".")  to the dictionary of keywords
        function_args["working_directory"]="."

        #Based on the name, call the function and capture the result
        function_result = function_map[function_name](**function_args)

        #Return types.Content with a from_function_response describing the result of the function call
        #-Note that from_function_response requires the response to be a dictionary, so shove the string result into a result field
        return types.Content(role="tool", parts=[types.Part.from_function_response(name=function_name,response={"result": function_result},)],)
