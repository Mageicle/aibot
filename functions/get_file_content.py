import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file and returns a string of the file contents, with a max character count of 10,000",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file, relative to the working directory (default is the working directory itself)",
                
            )
        }
    )
)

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
    


