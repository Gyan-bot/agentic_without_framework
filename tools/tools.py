def add(a: int, b: int):
    """Adds two numbers."""
    try:
        a = int(a)
        b = int(b)
        return {"result": a + b}
    except Exception as e:
        return {"error": f"Invalid inputs for add: {str(e)}"}


def multiply(a: int, b: int):
    """Multiplies two numbers."""
    try:
        a = int(a)
        b = int(b)
        return {"result": a * b}
    except Exception as e:
        return {"error": f"Invalid inputs for multiply: {str(e)}"}


TOOLS_METADATA = {
    "add": {
        "function": add,
        "description": "Adds two integers",
        "args": ["a", "b"]
    },
    "multiply": {
        "function": multiply,
        "description": "Multiplies two integers",
        "args": ["a", "b"]
    }
}

TOOLS = {
    name: meta["function"] for name, meta in TOOLS_METADATA.items()
}
