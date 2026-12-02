import subprocess
import time
import operator
import pyautogui
import json
import platform
from datetime import datetime
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

# Initialize LLM
llm = ChatOllama(model="llama3.2:3b", temperature=0)

# Tool 1 - Calculator
@tool
def calculator(a: float, b: float, operation: str) -> str:
    """Perform mathematical calculations using +, -, * or /."""

    operations = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv
    }

    if operation not in operations:
        return "Invalid operation"

    if operation == "/" and b == 0:
        return "Cannot divide by zero"

    result = operations[operation](a, b)

    subprocess.run(["open", "-a", "Calculator"])
    time.sleep(2)

    pyautogui.press("esc")
    pyautogui.write(f"{a:g}{operation}{b:g}=", interval=0.2)

    return f"Result: {result:g}"
# Tool 2 - Date and Time
@tool
def get_datetime() -> str:
    """Get the current date and time."""

    now = datetime.now()

    return now.strftime("%Y-%m-%d %H:%M:%S")
# Tool 3 - TextEdit
@tool
def open_notepad(text: str) -> str:
    """Open TextEdit and write the provided text."""

    subprocess.run(["open", "-a", "TextEdit"])
    time.sleep(2)

    pyautogui.hotkey("command", "n")
    time.sleep(1)

    pyautogui.write(text, interval=0.1)

    return "Text written successfully in TextEdit."

# Tool 4 - File Search
@tool
def search_files(directory: str, extension: str) -> str:
    """Search for files by name or extension in a directory."""

    folder = Path(directory).expanduser()

    if not folder.is_dir():
        return "Directory not found"

    pattern = extension if "*" in extension else "*" + extension
    files = list(folder.rglob(pattern))

    if not files:
        return "No matching files found"

    return "\n".join(str(file) for file in files)
# Tool 5 - File Creation
@tool
def create_file(directory: str, filename: str, content: str) -> str:
    """Create a text file with the provided content."""

    folder = Path(directory).expanduser()

    if not folder.is_dir():
        return "Directory not found"

    file_path = folder / Path(filename).name

    if file_path.exists():
        return "File already exists"

    file_path.write_text(content, encoding="utf-8")

    return f"File created successfully: {file_path}"
# Tool 6 - System Information
@tool
def system_information() -> str:
    """Get operating system, processor and memory information."""

    memory = subprocess.check_output(
        ["sysctl", "-n", "hw.memsize"],
        text=True
    )

    ram = int(memory.strip()) / (1024 ** 3)

    return (
        f"Operating System: {platform.system()}\n"
        f"OS Version: {platform.mac_ver()[0]}\n"
        f"Processor: {platform.processor() or platform.machine()}\n"
        f"RAM: {ram:.0f} GB"
    )

# Register All Tools
tools = [
    calculator,
    get_datetime,
    open_notepad,
    search_files,
    create_file,
    system_information
]

llm_with_tools = llm.bind_tools(tools)

tool_map = {t.name: t for t in tools}
# Agent Execution Loop
print("MULTIPLE TOOLS AI AGENT")
print("Type exit to stop")

while True:
    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    messages = [
        SystemMessage(
            content="Select and use the appropriate tool for the user request."
        ),
        HumanMessage(content=query)
    ]

    response = llm_with_tools.invoke(messages)

    try:
        calls = response.tool_calls

        if not calls:
            cleaned = response.content.replace(
                '""parameters"', '"parameters"'
            )

            data = json.loads(cleaned)

            calls = [{
                "name": data.get("name"),
                "args": data.get(
                    "parameters",
                    data.get("arguments", {})
                )
            }]

        for call in calls:
            name = call["name"]
            args = call["args"]

            if name in tool_map:
                print("Tool Selected:", name)

                result = tool_map[name].invoke(args)

                print("Tool Result:", result)
                print("Agent:", result)
            else:
                print("Unknown tool:", name)

    except Exception as e:
        print("Agent:", response.content)
        print("Error:", e)