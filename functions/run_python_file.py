import os
import subprocess


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.commonpath([target_file, abs_path]) == abs_path:
            if not os.path.isfile(target_file):
                return f'Error: "{file_path}" does not exist or is not a regular file'
            if not target_file.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file'
            command = ["python", target_file]
            if args is not None and len(args) > 0:
                command.extend(args)
            result = subprocess.run(
                args=command,
                cwd=working_directory,
                capture_output=True,
                text=True,
                timeout=50.0,
            )
            output = ""
            if result.returncode != 0:
                output += "Process exited with code X"
            if len(result.stdout) == 0 and len(result.stderr) == 0:
                output += "No output produced"
            else:
                if len(result.stdout) > 0:
                    output += f"STDOUT: {result.stdout}"
                if len(result.stderr) > 0:
                    output += f"STDERR: {result.stderr}"
            return output

        else:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except Exception as ex:
        return f"Error: executing Python file: {ex}"


schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Executes the specified python file in a specified directory relative to the working directory, providing exit code, stdout and stderr when available.",
        "parameters": {
            "type": "array",
            "items": [
                {
                    "file_path": {
                        "type": "string",
                        "description": "Path of the executable file to run, relative to the working directory (default is the working directory itself)",
                    },
                },
                {
                    "args": {
                        "type": "string",
                        "description": "A JSON-encoded string that holds a list of arguments to pass to the executable file.",
                    },
                },
            ],
        },
    },
}
