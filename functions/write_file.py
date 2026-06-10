import os

def write_file(working_directory: str, file_path: str, content: str) -> str:

    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_directory, file_path))
        is_valid_file = os.path.commonpath([absolute_working_directory, target_file]) == absolute_working_directory

        print(target_file)
        if not is_valid_file:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(name=file_path, exist_ok=True)
        
        with open(target_file, 'w') as file:
            file.write(content)
        
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: {e}'
