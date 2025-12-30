import os
from .config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    print(os.path.abspath(full_path))
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(os.path.abspath(full_path)):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(os.path.abspath(full_path), "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if len(file_content_string) == MAX_CHARS:
                return file_content_string + f'[...File "{file_path}" truncated at 10000 characters]' #+ f" {len(f.read())} characters"
            return file_content_string #+ f" {len(f.read())} characters"
        

    except Exception as e:
        return f"Error: {e}"

#print(get_file_content("calculator", "lorem.txt"))


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a file on the specified file_path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path, where the file to read is stored, relative to the working directory."
            ),
        },
    ),
)