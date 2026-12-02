import sqlite3
import json
import operator
from rag_pipeline import vectorstore

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage

# Initialize LLM
llm = ChatOllama(model="llama3.2:3b", temperature=0)

# Create SQLite Database
conn = sqlite3.connect("student_memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    information TEXT NOT NULL
)
""")

conn.commit()

# Save information to memory
def save_memory(information):
    cursor.execute(
        "INSERT INTO memory (information) VALUES (?)",
        (information,)
    )
    conn.commit()
    print("[MEMORY SAVED]", information)


# Memory Search Tool
@tool
def search_student_memory(query: str) -> str:
    """Retrieve previously stored student information."""

    cursor.execute(
        "SELECT information FROM memory ORDER BY id DESC"
    )

    records = cursor.fetchall()

    if not records:
        return "No memories found."

    return "\n".join(record[0] for record in records)
# Calculator Tool
@tool
def calculator(a: float, b: float, operation: str) -> str:
    """Perform calculations using +, -, * or /."""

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

    return f"Result: {result:g}"
# RAG Search Tool
@tool
def search_university_knowledge(query: str) -> str:
    """Search university documents for academic information."""

    docs = vectorstore.similarity_search(query, k=3)

    if not docs:
        return "No relevant information found."

    results = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page", "Unknown")

        results.append(
            f"Source: {source}\n"
            f"Page index: {page}\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(results)
# Register Tools
tools = [
    calculator,
    search_student_memory,
    search_university_knowledge
]

llm_with_tools = llm.bind_tools(tools)

tool_map = {t.name: t for t in tools}

# Agent Execution Loop
print("RAG POWERED UNIVERSITY AI AGENT")
print("SQLITE MEMORY ENABLED")
print("Type exit to stop")

history = []

while True:
    query = input("\nYou: ").strip()

    if query.lower() == "exit":
        conn.close()
        break

    if query.lower().startswith(("my name is", "i am", "i study", "i like")):
        save_memory(query)

    messages = [
        SystemMessage(
    content="You are an intelligent university AI assistant. "
    "Use search_student_memory for questions about the user. "
    "Use calculator for mathematical calculations. "
    "Use search_university_knowledge for questions about "
    "university courses, subjects and academic information. "
    "Answer university questions using retrieved documents."
)
    ] + history + [HumanMessage(content=query)]

    response = llm_with_tools.invoke(messages)

    try:
        calls = response.tool_calls

        if not calls:
            cleaned = response.content.replace(
                '""parameters"', '"parameters"'
            )

            try:
                data = json.loads(cleaned)

                calls = [{
                    "name": data.get("name"),
                    "args": data.get(
                        "parameters",
                        data.get("arguments", {})
                    )
                }]

            except ValueError:
                calls = []

        answer = response.content

        for call in calls:
            name = call["name"]

            if name in tool_map:
                print("[TOOL SELECTED]", name)

                result = tool_map[name].invoke(call["args"])

                print("[TOOL RESULT]", result)

                answer = llm.invoke(
                    messages + [
                        HumanMessage(
                            content=f"Tool result: {result}. "
                            "Answer the original user question."
                        )
                    ]
                ).content

        print("Agent:", answer)

        history.append(HumanMessage(content=query))

        from langchain_core.messages import AIMessage
        history.append(AIMessage(content=answer))

        print("[SHORT-TERM MEMORY] Conversation updated.")

    except Exception as e:
        print("Error:", e)