import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_workdir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(abs_workdir, file_path)
        )
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        validated_dir = os.path.commonpath([abs_workdir, target_dir]) == abs_workdir

        if not validated_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    except:
        return "Error: os path call error."
    os.makedirs(
        os.path.dirname(target_dir), exist_ok=True
    )

    try:
        with open(target_dir, "w") as f:
            f.write(content)
    except:
        return f"Error: {target_dir}"

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'