import subprocess
import time
import operator
import pyautogui
import json

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
# Initialize LLM
llm = ChatOllama(model="llama3.2:3b", temperature=0)

# Create Calculator Tool
@tool
def calculator(a: float, b: float, operation: str) -> str:
    """Calculate two numbers using +, -, * or /."""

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
# Register Tool with LLM
tools = [calculator]
llm_with_tools = llm.bind_tools(tools)

# Agent Execution Loop
print("CALCULATOR AI AGENT")
print("Type exit to stop")

while True:
    query = input("\nYou: ")

    if query.lower() == "exit":
        break

    messages = [
        SystemMessage(
            content="Use the calculator tool for mathematical calculations."
        ),
        HumanMessage(content=query)
    ]

    response = llm_with_tools.invoke(messages)

    if response.tool_calls:
        for call in response.tool_calls:
            print("Tool Selected:", call["name"])
            result = calculator.invoke(call["args"])
            print("Tool Result:", result)
            print("Agent:", result)

    else:
        try:
            cleaned = response.content.replace('""parameters"', '"parameters"')
            data = json.loads(cleaned)

            if data.get("name") == "calculator":
                args = data.get("parameters", data.get("arguments"))
                print("Tool Selected: calculator")
                result = calculator.invoke(args)
                print("Tool Result:", result)
                print("Agent:", result)
            else:
                print("Agent:", response.content)

        except (ValueError, TypeError):
            print("Agent:", response.content)