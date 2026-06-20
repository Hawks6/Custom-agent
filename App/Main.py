import argparse
import os
import sys
import json
from openai import OpenAI
from dotenv import load_dotenv
from tools import all_tools, execute_write, execute_read, execute_bash,execute_edit

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = os.getenv("OPENROUTER_BASE_URL", default="https://openrouter.ai/api/v1")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("-p", required=True)
    args = p.parse_args()

    if not API_KEY:
        raise RuntimeError("OPENROUTER_API_KEY is not set")

    client = OpenAI(api_key=API_KEY, base_url=BASE_URL)
    messages = [{"role": "user", "content": args.p}]

    while True:
        chat = client.chat.completions.create(
            model="openai/gpt-oss-120b:free",
            messages=messages,
            tools = all_tools )
            

        message = chat.choices[0].message
        if message.tool_calls:
            # step 1 — append assistant message to history
            messages.append({
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments
                        }
                    }
                    for tc in message.tool_calls
                ]
            })
            for tc in message.tool_calls:
                args = json.loads(tc.function.arguments)
                if tc.function.name == "Read":
                    print(f"[Tool Call] Reading: {args.get('file_path')}")
                    result = execute_read(args["file_path"])
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": result
                    })
                elif tc.function.name == "Write":
                    print(f"[Tool Call] Writing: {args['file_path']}")
                    result = execute_write(args["file_path"], args["content"])
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": result
                    })
                elif tc.function.name == "Edit":
                    print(f"[Tool Call] editing: {args['file_path']}")
                    result = execute_edit(args["file_path"], args["old_string"], args["new_string"])
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": result
                    })
                elif tc.function.name == 'Bash':
                    print(f"[Tool Call] Running bash: {args['command']}")
                    result = execute_bash(args["command"])
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": result
                    })

        else:
            print(message.content)
            break


if __name__ == "__main__":
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
    main()
