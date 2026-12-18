import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute python file",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to run the python file, relative to the working directory",
                },
                "args": {
                    "type": "list of strings",
                    "description": "optional arguments to pass during execution",
                },
            },
            "required": ["file_path"],
        },
    },
}


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    if not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    try:
        abs_workdir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(
            os.path.join(abs_workdir, file_path)
        )
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        validated_dir = os.path.commonpath([abs_workdir, target_dir]) == abs_workdir

        if not validated_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    except:
        return "Error: os path call error."

    command = ["python", target_dir]
    if args:
        command += args

    try:
        completed_process = subprocess.run(command, text=True, timeout=30)
    except:
        return f"Error: {target_dir}"

    stderr = completed_process.stderr
    stdout = completed_process.stdout
    result = ""
    if completed_process.returncode:
        result += f"Process exited with code {completed_process.returncode}\n"
    if not stderr and not stdout:
        result += "No output produced\n"
    result += "STDOUT:\n"
    if stdout:
        result += stdout
    result += "STDERR:\n"
    if stderr:
        result += stderr

    return result
