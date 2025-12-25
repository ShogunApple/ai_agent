import os
from config import MAX_CHARS
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read the specified file relative to the working directory, returning the content inside the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
         properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file that we want to read contents from, realtive to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

def get_file_content(working_directory, file_path):
    try:
    #check that the targeted directory is within the working directory, return some errors if invalid
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        valid_target_file = os.path.commonpath([abs_path, target_file]) == abs_path
        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        #Time to start reading the file
        file_to_read = open(target_file)
        file_string = file_to_read.read(MAX_CHARS)
        if file_to_read.read(1):
            file_string += f'[...File "{file_path}" truncated at {MAX_CHARS}]'
        return file_string   
    except Exception as e:
        return "Error: " + e
    