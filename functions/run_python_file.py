import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.exists(os.path.abspath(full_path)):
        return f'Error: File "{file_path}" not found.'
    if not os.path.abspath(full_path).endswith("py"):
        return f'Error: "{file_path}" is not a Python file.'
    try:
        commands = ["python3", os.path.abspath(full_path)]
        if len(args) > 0:
            commands.extend(args)
        p1 = subprocess.run(commands, capture_output=True, timeout=30, text=True, cwd=os.path.abspath(working_directory))
        output = []
        if p1.stdout:
            output.append(f"STDOUT:\n{p1.stdout}")
        if p1.stderr:
            output.append(f"STDERR:\n{p1.stderr}")

        if p1.returncode != 0:
            output.append(f"Process exited with code {p1.returncode}")

        return "\n".join(output) if output else "No output produced."
    except Exception as e:
        return f"Error: executing Python file: {e}"

    
    
#print(run_python_file("../calculator", "main.py", ["5 + 10"]))

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes Python files located at file path with optional arguments, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file path where the file execute is stored or will be created, relative to the working directory.",
            ), "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="A single argument to pass to the Python file.",
                ),
                description="args are additional arguments or flags. args are optional",
            ),
        },
    ),
)  
