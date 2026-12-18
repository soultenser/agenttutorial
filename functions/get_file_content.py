import os

MAX_CHARS = 10000

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Get content of the selected file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to get the content from, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}


def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_workdir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(abs_workdir, file_path)
        )
        if os.path.isdir(target_dir):
            return f'Error: File not found or is not a regular file: "{target_dir}"'

        validated_dir = os.path.commonpath([abs_workdir, target_dir]) == abs_workdir

        if not validated_dir:
            return f'Error: Cannot read "{target_dir}" as it is outside the permitted working directory'
    except:
        return "Error: os path call error."

    try:
        with open(target_dir, "r") as f:
            content = f.read(MAX_CHARS)

            if f.read(1):
                content += f'[...File "{target_dir}" truncated at {MAX_CHARS} characters]'
    except:
        return f"Error: {target_dir}"

    return content
