import os
from google.genai import types



def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)            #os.path.abspath(): Get an absolute path from a relative path

    target_dir = os.path.abspath(os.path.join(working_directory, directory))

    if not target_dir.startswith(abs_working_dir):                  #.startswith(): Check if a string starts with a substring    
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(target_dir):        
        return f'Error: "{directory}" is not a directory'           #os.path.isdir(): Check if a path is a directory

    try:
        # Retrieve a list of the files in the nominated directory  
        list_files = os.listdir(target_dir)                       #os.listdir(): Returns a list containing the contents of a directory
        list_directory_contents =[]
        
        #list_directory_contents.append(f"Abs_work_Dir:{abs_working_dir}")
        #list_directory_contents.append(f"Full_Path   :{target_dir}")

        for item in list_files:
            filename = item
            str_full_filename = os.path.join(target_dir, filename)  #os.path.join(): Join two paths together safely (handles slashes)
            file_size = os.path.getsize(str_full_filename)          #os.path.getsize(): Get the size of a file
            is_dir = os.path.isdir(str_full_filename)               #os.path.isdir(): Check if a path is a directory
                                                                    #os.path.isfile(): Check if a path is a file
            list_directory_contents.append(f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}")

        return "\n".join(list_directory_contents)                   #.join(): Join a list of strings together with a separator
        

    except Exception as e:
        return f"Error: {e}"
    


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. Use '.' for the root working directory.",                
            ),
        },
    ),
)    