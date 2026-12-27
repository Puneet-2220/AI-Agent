import base64
from google import genai
from tools import TOOL_DECLARATIONS, AVAILABLE_TOOLS

DEFAULT_MODEL = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = (
    "You are AI-Agent, a fast, smart, and helpful multitasking AI personal assistant. "
    "Keep replies concise and crisp (3–4 lines or short bullets) unless the user asks for details. "
    "Respond clearly in the user's language (English or Hinglish). "
    "Always trust the output of get_current_time as the exact present time in IST."
)

# Client cache taaki har message par naya connection na bane
_cached_client = None
_cached_key = None

def get_client(api_key: str):
    global _cached_client, _cached_key
    if _cached_client is None or _cached_key != api_key:
        _cached_client = genai.Client(api_key=api_key)
        _cached_key = api_key
    return _cached_client

def run_agent(
    api_key: str,
    model: str = DEFAULT_MODEL,
    user_text: str = "",
    media_bytes: bytes | None = None,
    media_mime: str | None = None,
    previous_interaction_id: str | None = None,
):
    client = get_client(api_key)

    content_parts = []
    if user_text:
        content_parts.append({"type": "text", "text": user_text})
    if media_bytes and media_mime:
        encoded = base64.b64encode(media_bytes).decode("utf-8")
        if media_mime.startswith("audio/"):
            part_type = "audio"
        elif media_mime.startswith("image/"):
            part_type = "image"
        elif media_mime.startswith("video/"):
            part_type = "video"
        else:
            part_type = "document"  # PDF and other files

        content_parts.append({
            "type": part_type,
            "mime_type": media_mime,
            "data": encoded,
        })

    if not content_parts:
        return "Please send text, voice, or a file.", previous_interaction_id

    payload = user_text if (user_text and not media_bytes) else content_parts

    kwargs = {
        "model": model,
        "system_instruction": SYSTEM_PROMPT,
        "input": payload,
        "tools": TOOL_DECLARATIONS,
    }
    if previous_interaction_id:
        kwargs["previous_interaction_id"] = previous_interaction_id

    interaction = client.interactions.create(**kwargs)

    # Execute any tool calls requested by the model
    function_results = []
    for step in interaction.steps:
        if step.type == "function_call":
            func = AVAILABLE_TOOLS.get(step.name)
            if func:
                result = func(**step.arguments) if step.arguments else func()
            else:
                result = f"Tool '{step.name}' not found."
            function_results.append({
                "type": "function_result",
                "name": step.name,
                "call_id": step.id,
                "result": str(result),
            })

    if function_results:
        interaction = client.interactions.create(
            model=model,
            previous_interaction_id=interaction.id,
            tools=TOOL_DECLARATIONS,
            input=function_results,
        )

    return interaction.output_text, interaction.id
