import os

def get_files_info(working_directory, directory="."):
    try:
        # Gets the absolute working directory of the set working directory
        absolute_working_directory = os.path.abspath(working_directory)
        # String build and normalize the target directory
        target_directory = os.path.normpath(os.path.join(absolute_working_directory, directory))
        # Ensure target directory is within working directory
        is_valid_path = os.path.commonpath([absolute_working_directory, target_directory]) == absolute_working_directory
        
        # Validation
        if not os.path.isdir(target_directory):
            return f'Error: "{directory}" is not a directory'

        if not is_valid_path:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        ## Create string builder for full directory output
        string_builder = f"Result for {directory} directory:"
        for entry in os.scandir(target_directory):
            file_name = entry.name
            file_size = entry.stat().st_size
            is_dir = entry.is_dir()
            string_builder += f"\n- {file_name}: file_size={file_size}, is_dir={is_dir}"

        return string_builder
    except Exception as e:
        print(f"Error: {e}")



