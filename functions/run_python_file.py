import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute the specified python file relative to the working directory with optimal arguments if included",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file that we want to execute, realtive to the working directory, returned as a string",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Optional arguments"
            )
        },
        required=["file_path"],
    ),
)

def run_python_file(working_directory, file_path, args=None):
    try:
    #check that the targeted directory is within the working directory, return some errors if invalid
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path
        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]
        if args is not None: command.extend(args)
        #print(target_file)
        completed_process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        return_string = ""
        if completed_process.returncode != 0:
            return_string += f"Process Exited with code {completed_process.returncode}\n"
        if (completed_process.stdout == "") & (completed_process.stderr == ""):
            return_string += f"No output produced\n"
        if completed_process.stdout != "":
            return_string += f"STDOUT: {completed_process.stdout}\n"
        if completed_process.stderr != "":
            return_string += f"STDERR: {completed_process.stderr}\n"
        return return_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

