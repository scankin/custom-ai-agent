import os

def get_files_info(working_directory, directory="."):
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_directory = os.path.normpath(os.path.join(absolute_working_directory, directory))

        is_valid_path = os.path.commonpath([absolute_working_directory, target_directory]) == absolute_working_directory

        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        if not is_valid_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        return f'Success: "{directory}" is within the working directory'
    except Exception as e:
        print(f"Error: {e}")



