import os


def write_file(working_directory, file_path, content=0):
    full_path = os.path.join(working_directory, file_path)
    full_path_dir = os.path.dirname(os.path.abspath(full_path))
    #print(os.path.abspath(full_path))
    if not os.path.abspath(full_path).startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    #print(os.path.dirname(os.path.abspath(full_path)), " dirname!!!")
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