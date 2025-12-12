import os
from google.genai import types


def write_file(working_directory, file_path, content):
    full_path = os.path.join(working_directory, file_path)
    full_path_dir = os.path.dirname(os.path.abspath(full_path))
    #print(os.path.abspath(full_path))
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    #print(os.path.dirname(os.path.abspath(full_path)), " dirname!!!")
    if os.path.exists(os.path.abspath(full_path)) and os.path.isdir(os.path.abspath(full_path)):
        return f'Error: "{file_path}" is a directory, not a file'

    try:
        if not os.path.exists(full_path_dir):
            os.makedirs(full_path_dir)
            print("directory created at ", full_path_dir)
        with open(os.path.abspath(full_path), "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    



    except Exception as e:
        return f"Error: {e}"


#print(write_file("./stuff/another", "more/alt-stuff.txt", "some new stuff in here"))


schema_get_files_info = types.FunctionDeclaration(
    name="write_file",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)