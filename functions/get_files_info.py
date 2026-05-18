import os

def get_files_info(working_directory, directory="."):
    try:
        path = os.path.normpath(os.path.join(os.path.abspath(working_directory), directory))
        is_valid_path = os.path.commonpath(working_directory, directory) == path
        if not is_valid_path:
            raise FileNotFoundError

        return is_valid_path
    except Exception:
        print(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')



