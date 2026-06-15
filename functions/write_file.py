import os
from google.genai import types

def write_file(working_directory : str, file_path: str, content : str) -> str:
    try: 
        working_directory_absolute = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_absolute, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_directory_absolute, target_dir]) == working_directory_absolute
        if not valid_target_dir:
            return f'Error: Cannot list "{target_dir}" as it is outside the permitted working directory'
    
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_dir), exist_ok=True)

        with open(target_dir,"w") as f: 
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e: 
        return f"Error validating file path: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to  a specified file relative to the working directory, creating any necessary directories. Will not write to paths outside the working directory or to directories.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory"
                ),
                "content": types.Schema(
                    type=types.Type.STRING,
                    description="Content to write to the file"
            ),
        },
        required=["file_path", "content"]
    ),
)