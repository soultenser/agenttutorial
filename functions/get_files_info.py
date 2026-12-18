import os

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


def get_files_info(working_directory: str, directory: str = ".") -> str:
    items = []
    try:
        abs_workdir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(abs_workdir, directory)
        )
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        validated_dir = os.path.commonpath([abs_workdir, target_dir]) == abs_workdir

        if not validated_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    except:
        return "Error: os path call error."

    for item in os.listdir(target_dir):
        full_path = os.path.join(target_dir, item)
        items.append(
            {
                "name": os.path.basename(full_path),
                "file_size": os.path.getsize(full_path),
                "is_dir": os.path.isdir(full_path)
            }
        )

    final = ""
    for item in items:
        final += f" - {item["name"]}: file_size={item["file_size"]} bytes, is_dir={item["is_dir"]}\n"

    return final

# get_files_info("calculator", "pkg")