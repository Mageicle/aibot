import os, subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Returns a string that contains the values STDOUT and STDERR",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path to the file, relative to the working directory (default is the working directory itself)"),
            
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A string of args that is added to the command output",


            )
            
        }
    )
)




def run_python_file(working_directory, file_path, args=None):
    try:

        working_dir_abs = os.path.abspath(working_directory)
        file_join =  os.path.abspath(os.path.join(working_dir_abs, file_path))
        valid_file = os.path.commonpath([working_dir_abs, file_join]) == working_dir_abs

        if not valid_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(file_join):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
       

        command = ["python", file_join]
        if args is not None:
            command.extend(args)
        
        completed_process = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30)
        
        completed_process_output = ""

        if completed_process.returncode != 0:
            completed_process_output += f'Process exited with code {completed_process.returncode}\n'
        if completed_process.stderr == "" and completed_process.stdout == "":
            completed_process_output += "No output produced"
        else:
            completed_process_output += f'STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}'
        return completed_process_output

    except Exception as e:
        return f'Error: {e}'