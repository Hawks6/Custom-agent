import subprocess

def execute_bash(command):
    process = subprocess.run(command, shell=True, capture_output=True, text=True)
    return process.stdout + process.stderr

def execute_read(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()

def execute_write(file_path, content):
    with open(file_path, 'w', encoding='utf-8') as f :
        f.write(content)
        return f"wrote {file_path}"

def execute_edit(file_path, old_string, new_string):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        if(old_string not in content):
            return f"Error: could not find the specified text in {file_path}"
        else:
            updates = content.replace(old_string, new_string, 1)
            with open(file_path, 'w', encoding='utf-8') as f :
                f.write(updates)
                return f"edited {file_path}"


all_tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "Read",
                        "description": "Read and return the contents of a file",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {
                                    "type": "string",
                                    "description": "The path to the file to read"
                                }
                            },
                            "required": ["file_path"]
                        }
                    }},
                    {
                    "type": "function",

                    "function":{
                        "name":"Write",
                        "description": "Create or overwrite a file with the given content",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {
                                    "type": "string",
                                    "description": "The path to the file to write"
                                },
                                "content":{
                                    "type": "string",
                                    "description": "The content to overwrite or add to"            
                                } 
                            },
                            "required": ["file_path","content"]
                    }
                      }  },
                      {
                    "type": "function",

                    "function":{
                        "name":"Edit",
                        "description": "Replace a specific string in a file with new content.Use this instead of Write when editing part of a file",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {
                                    "type": "string",
                                    "description": "The path to the file to write"
                                },
                                "old_string":{
                                    "type": "string",
                                    "description": "exact text to find and replace"            
                                },
                                "new_string":{
                                    "type": "string",
                                    "description": "text to replace it with"            
                                } 
                            },
                            "required": ["file_path","old_string","new_string"]
                    }
                      }  },
                                        {
                    "type": "function",

                    "function":{
                        "name":"Bash",
                        "description": "Run a shell command and return its output",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "command":{
                                    "type": "string",
                                    "description": "the shell command to run"            
                                } 
                            },
                            "required": ["command"]
                    }
                      }  }

            ]
        
