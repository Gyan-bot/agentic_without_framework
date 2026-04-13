import json
from tools.tools import TOOLS_METADATA


def parse_tool_call(response: str):
    try:
        lines = response.strip().split("\n")

        if len(lines) < 2:
            return None, None

        # Extract tool name
        if not lines[0].startswith("TOOL:"):
            return None, None

        tool_name = lines[0].replace("TOOL:", "").strip()

        # Extract args
        if not lines[1].startswith("ARGS:"):
            return None, None

        args_str = lines[1].replace("ARGS:", "").strip()
        args = json.loads(args_str)

        # Validate tool
        if tool_name not in TOOLS_METADATA:
            return None, None

        # Validate args
        expected_args = TOOLS_METADATA[tool_name]["args"]

        for arg in expected_args:
            if arg not in args:
                return None, None

        return tool_name, args

    except Exception:
        return None, None