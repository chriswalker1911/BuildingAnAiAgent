import os
import config
from google.genai import types

def get_file_content(working_directory : str, file_path : str) -> str:
    try: 
        working_directory_absolute = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_absolute, file_path))
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_directory_absolute, target_dir]) == working_directory_absolute
        if not valid_target_dir:
            return f'Error: Cannot list "{target_dir}" as it is outside the permitted working directory'

        #if the path isn't a file, return an error message
        if not os.path.isfile(target_dir):
            return f'Error: "{target_dir}" is not a file'

        with open(target_dir, 'r') as f:
            file_content_string = f.read(config.MAX_CHARS)
            if f.read(1):  # Check if there's more content after reading MAX_CHARS
                file_content_string += f'[...File "{file_path}" truncated at {config.MAX_CHARS} characters]'
        return file_content_string


    except Exception as e:
        return f"Error reading file: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file relative to the working directory, with a maximum character limit to prevent excessive output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory"
                ),
            },
            required=["file_path"]
    ),
)