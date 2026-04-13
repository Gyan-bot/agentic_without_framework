from tools.tools import TOOLS_METADATA
from services.rag_service import build_context


def build_tools_prompt():
    """
    Dynamically builds tool descriptions from metadata.
    """
    tools_desc = ""
    
    for name, meta in TOOLS_METADATA.items():
        args = ", ".join(meta["args"])
        tools_desc += f"{name}({args}): {meta['description']}\n"
    
    return tools_desc


SYSTEM_PROMPT = """
You are an intelligent agent.

You must ALWAYS respond in ONE of the following formats:

1. THINK:
THINK: <your reasoning>

2. TOOL CALL:
TOOL: <tool_name>
ARGS: {"arg1": value1, ...}

3. FINAL ANSWER:
FINAL: <your final answer>

Rules:
- Think step by step before acting
- Use tools for calculations or external operations
- Use provided CONTEXT if available to answer knowledge questions
- NEVER skip the format
- NEVER mix formats
- Always use valid JSON for ARGS
"""


def build_prompt(user_query: str, state: list):
    """
    Builds the full prompt including:
    - system instructions
    - tool descriptions
    - RAG context
    - conversation state
    """
    
    tools_prompt = build_tools_prompt()
    context = build_context(user_query)

    prompt = SYSTEM_PROMPT + "\n\n"

    #  Tools
    prompt += "Available Tools:\n"
    prompt += tools_prompt + "\n"

    #  RAG Context
    if context:
        prompt += context + "\n"

    #  User Query
    prompt += f"User Query: {user_query}\n\n"

    #  Agent Memory (State)
    if state:
        prompt += "Previous Steps:\n"
        for step in state:
            prompt += step + "\n"

    return prompt