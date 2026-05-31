import os
import subprocess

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