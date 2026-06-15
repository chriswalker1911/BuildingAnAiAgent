import os
import subprocess
from google.genai import types


def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try: 
        working_directory_absolute = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory_absolute, file_path))

        # Will be True or False
        valid_target_dir = os.path.commonpath([working_directory_absolute, target_dir]) == working_directory_absolute
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python" , target_dir]
        if args: 
            command.extend(args)
        
        result = subprocess.run(command,
                                cwd=working_directory_absolute,
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE, 
                                 text=True,
                                  timeout=30 )
        
        outer_part = []
        if result.returncode != 0:
            outer_part.append(f"Process exited with code {result.returncode}")

        #refactor this to be more concise and handle the case where both stdout and stderr are empty
        if not result.stdout and not result.stderr:
            outer_part.append("No output produced")
        else: 
            outer_part.append(f"\nSTDOUT:{result.stdout}\nSTDERR:{result.stderr}")

        return "\n".join(outer_part)
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file with optional arguments, returning the combined standard output and standard error, while ensuring the file is within the permitted working directory for security",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to pass to the Python script"
                )
            ),
        },
    ),

)