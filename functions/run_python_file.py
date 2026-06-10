import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(absolute_working_directory, file_path))

        is_valid_path = os.path.commonpath([absolute_working_directory, target_file]) == absolute_working_directory

        if not is_valid_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if target_file.split(".")[1] != "py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file]

        if args:
            command.extend(args)

        run_command = subprocess.run(command, capture_output=True ,text=True, timeout=30.0, cwd=working_directory)

        string_builder = ""

        if run_command.returncode != 0:
            string_builder += f"Process exited with code {run_command.returncode}"

        print(f"stdout: {run_command.stdout}")
        print(f"stderr: {run_command.stderr}")

        if run_command.stdout == None and run_command.stderr == None:
            string_builder += "No output produced \n"
        elif run_command.stdout:
            string_builder += f"STDOUT: {run_command.stdout}"
        elif run_command.stderr:
            string_builder += f"STDERR: {run_command.stderr}"

        return string_builder
    except Exception as e:
        return f"Error: executing Python file: {e}"

