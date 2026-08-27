import os


def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        if os.path.commonpath([target_dir, abs_path]) == abs_path:
            if os.path.isdir(target_dir):
                output = "Result for current directory:"
                for line in list_files(target_dir):
                    output += "\n" + line
                return output
            else:
                return f'Error: "{directory}" is not a directory'
        else:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except Exception as ex:
        return f"Error: {ex}"


def list_files(directory: str):
    content = os.listdir(directory)
    for file in content:
        full_path = os.path.join(directory, file)
        yield f"  - {file}: file_size={os.path.getsize(full_path)} bytes, is_dir={os.path.isdir(full_path)}"


schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
