import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str :
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_directory, file_path))

        is_valid_path = os.path.commonpath([absolute_working_directory, target_file]) == absolute_working_directory

        if not is_valid_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        with open(target_file, 'r') as file:
            content = file.read(MAX_CHARS)
            if file.read(MAX_CHARS + 1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            file.close()
            return content
    except Exception as e:
        return f'Error: {e}'
    

