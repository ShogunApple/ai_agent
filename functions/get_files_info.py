import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description=" Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["directory"],
    ),
)

def get_files_info(working_directory, directory="."):
    try:

        #check that the targeted directory is within the working directory, return some errors if invalid
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        elif not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'
        
        items_in_dir = os.listdir(target_dir)
        item_info = check_info(list_of_items=items_in_dir, target_directory= target_dir)
        final_string = ""
        if directory == ".":
            final_string += "Results for current directory:\n"
        else:
            final_string += "Results for '{directory}' directory:\n"
        for item in item_info:
            final_string += f"{item}\n"
        return final_string
    except Exception as e:
        return "Error: " + e
    #function that takes a list of things in the directory, and returns a list of strings with all the info
def check_info(list_of_items, target_directory):
    info_list = []
    for item in list_of_items:
        item_path = os.path.join(target_directory, item)
        info = f"   - {item}: file_size={os.path.getsize(item_path)} bytes, is_dir={os.path.isdir(item_path)}"
        info_list.append(info)
    return info_list
    