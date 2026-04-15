from langchain.tools import Tool


# Simple calculator tool
def calculator_tool(query):
    try:
        return str(eval(query))
    except:
        return "Invalid math expression"


tools = [
    Tool(
        name="Calculator",
        func=calculator_tool,
        description="Useful for solving math problems"
    )
]