import os
from google.genai import types

def get_files_info(working_directory, directory="."):
  try: 
    working_directory_absolute = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_absolute, directory))

        # Will be True or False
    valid_target_dir = os.path.commonpath([working_directory_absolute, target_dir]) == working_directory_absolute

    if not valid_target_dir:
       return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    #if the path isn't a directory, return an error message
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    
    
    list_of_files = []
    for file in os.listdir(target_dir): 
        file_path = os.path.join(target_dir, file)
        list_of_files.append(f"- {file}: file_size={os.path.getsize(file_path)} bytes, is_dir={os.path.isdir(file_path)}")
    
    list_of_files_str = "\n".join(list_of_files)
    return list_of_files_str

  except Exception as e: 
     return f"Error listing files: {e}"
  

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

