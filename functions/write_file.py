import os
from google.genai import types


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file and returns a string with the number of characters written",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path", "content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file, relative to the working directory (default is the working directory itself)"),
            
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content that is being written to the file.",


            )
            
        }
    )
)



def write_file(working_directory, file_path, content):
    try:
    
        working_dir_abs = os.path.abspath(working_directory)
        file_join =  os.path.abspath(os.path.join(working_dir_abs, file_path))
        valid_file = os.path.commonpath([working_dir_abs, file_join]) == working_dir_abs

        if not valid_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(file_join):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        parent_dirs = os.path.dirname(file_join)

        os.makedirs(parent_dirs, exist_ok=True)

        with open(file_join, mode='w') as f:
            f.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'