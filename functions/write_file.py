import os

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