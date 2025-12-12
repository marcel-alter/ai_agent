import os
from google.genai import types



def get_files_info(working_directory, directory="."):
    full_path = os.path.join(working_directory, directory)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not os.path.isdir(os.path.abspath(full_path)):
        
        return f'Error: "{directory}" is not a directory'
    try:
        content = os.listdir(os.path.abspath(full_path))
    #print(os.path.abspath(os.path.join(full_path, content[1])))
    #print(os.path.getsize(os.path.abspath(os.path.join(full_path, content[1]))))
        result = []
        for i in range(len(content)):
            result.append(f"- {content[i]}: file_size={os.path.getsize(os.path.abspath(os.path.join(full_path, content[i])))} bytes, is_dir={os.path.isdir(os.path.abspath(os.path.join(full_path, content[i])))}")

        return "\n".join(result)
    except Exception as e:
        return f"Error: {e}"

#print(get_files_info("../calculator", "."))

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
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