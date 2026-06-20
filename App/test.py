import subprocess
import platform

# Use Windows 'dir' command on Windows, 'ls -l' on others
# if platform.system() == "Windows":
#     command = ["cmd", "/c", "dir"]
# else:
#     command = ["ls", "-l"]

# result =  subprocess.run(
#     command,
#     capture_output=True,
#     text =  True,
#     timeout=5,
#     check=True
# )
# print(result.stdout)
# print(result.stderr)

# def execute_bash(command):
#     process = subprocess.run(command, capture_output=True, text=True)
#     result = print (process.stdout + process.stderr)
#     return result
# command = ["cmd", "/c", "dir"]

# execute_bash(command)
def execute_edit(file_path, old_string, new_string):
    with open(file_path, 'r') as f:
        content = f.read()
        if(old_string not in content):
            return f"Error: could not find the specified text in {file_path}"
        else:
            updates = content.replace(old_string, new_string, 1)
            with open(file_path, 'w', encoding='utf-8') as f :
                f.write(updates)

execute_edit(r"C:\for use\projects-antigravity\Iris\App\summary.txt","environment", "env")