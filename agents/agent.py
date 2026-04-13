from utils.prompt_builder import build_prompt
from utils.llm import call_llm
from utils.parser import parse_tool_call
from tools.tools import TOOLS_METADATA


def run_agent(query: str):
    state = []

    for _ in range(10):
        prompt = build_prompt(query, state)
        response = call_llm(prompt)

        if response.startswith("FINAL:"):
            return response.replace("FINAL:", "").strip()

        elif response.startswith("THINK:"):
            thought = response.replace("THINK:", "").strip()
            state.append(f"THINK: {thought}")

        elif response.startswith("TOOL:"):
            tool_name, args = parse_tool_call(response)

            if tool_name is not None and args is not None:
                try:
                    tool_func = TOOLS_METADATA[tool_name]["function"]
                    result = tool_func(**args)
                except Exception as e:
                    result = {"error": str(e)}

                state.append(f"TOOL: {tool_name}")
                state.append(f"ARGS: {args}")
                state.append(f"RESULT: {result}")

            else:
                state.append("ERROR: Invalid tool call")

        else:
            state.append("ERROR: Invalid response format")

    return "ERROR: Max iterations reached"