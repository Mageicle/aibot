import os
from config import MAX_CHARS

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_join =  os.path.abspath(os.path.join(working_dir_abs, file_path))
        valid_file = os.path.commonpath([working_dir_abs, file_join]) == working_dir_abs

        if not valid_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(file_join):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(file_join, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            content = file_content_string
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return content
    
    except Exception as e:
        return f'Error: {e}'
    


