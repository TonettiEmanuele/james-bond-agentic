import os


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, file_path))
        if os.path.commonpath([target_file, abs_path]) == abs_path:
            if not os.path.isdir(target_file):
                MAX_CHARS = 10_000
                with open(target_file) as f:
                    file_content = f.read(MAX_CHARS)
                    if f.read(1):
                        file_content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                    return file_content
            else:
                return f'Error: File not found or is not a regular file: "{file_path}"'
        else:
            return f'Error: Cannot list "{target_file}" as it is outside the permitted working directory'
    except Exception as ex:
        return f"Error: {ex}"


schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Gets the text contents of a file in a specified directory relative to the working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the specified file to get its contents, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
