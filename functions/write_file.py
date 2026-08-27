import os


def write_file(working_directory: str, file_path: str, content: str):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.commonpath([target_file, abs_path]) == abs_path:
            if os.path.isdir(target_file):
                return f'Error: Cannot write to "{file_path}" as it is a directory'
            parent = os.path.dirname(target_file)
            os.makedirs(parent, exist_ok=True)
            with open(target_file, "w") as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        else:
            return f'Error: Cannot write to "{target_file}" as it is outside the permitted working directory'
    except Exception as ex:
        return f"Error: {ex}"


schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes the specified text content into the specified file in a specified directory relative to the working directory. Overwrites the file if it already exists.",
        "parameters": {
            "type": "array",
            "items": [
                {
                    "file_path": {
                        "type": "string",
                        "description": "Path of the file to write into, relative to the working directory (default is the working directory itself)",
                    },
                },
                {
                    "content": {
                        "type": "string",
                        "description": "Contents of the file to write.",
                    }
                },
            ],
        },
    },
}
