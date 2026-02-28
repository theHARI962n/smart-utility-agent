from langchain.tools import tool

@tool
def calculator(expression: str) -> str:
    """
    Use this tool to evaluate basic math expressions.
    Example input: "45 * 78"
    """
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error: {str(e)}"