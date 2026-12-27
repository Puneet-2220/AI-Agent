from datetime import datetime, timedelta, timezone

def get_current_time() -> str:
    """Returns the current local date and time in India (IST)."""
    ist = timezone(timedelta(hours=5, minutes=30))
    return datetime.now(ist).strftime("%Y-%m-%d %H:%M:%S IST")

def calculate(expression: str) -> str:
    """Safely evaluates a basic mathematical expression."""
    try:
        allowed = set("0123456789+-*/(). ")
        if not all(c in allowed for c in expression):
            return "Invalid characters in expression."
        return str(eval(expression))
    except Exception as e:
        return f"Calculation error: {e}"

TOOL_DECLARATIONS = [
    {
        "type": "function",
        "name": "get_current_time",
        "description": "Gets the current date and time in Indian Standard Time (IST).",
        "parameters": {"type": "object", "properties": {}},
    },
    {
        "type": "function",
        "name": "calculate",
        "description": "Evaluates a basic math expression like '25 * 4 + 10'.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "The math expression to evaluate.",
                }
            },
            "required": ["expression"],
        },
    },
]

AVAILABLE_TOOLS = {
    "get_current_time": get_current_time,
    "calculate": calculate,
}
