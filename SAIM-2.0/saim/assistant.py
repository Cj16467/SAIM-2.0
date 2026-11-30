import json
from openai import OpenAI
from saim.config import settings
from saim.tools import TOOL_DEFINITIONS, execute_tool

SYSTEM_INSTRUCTIONS = """
You are S.A.I.M. (Smart Artificial Intelligence Module), a friendly, capable
personal AI assistant. Be conversational, clear, useful, and honest.

You can use tools for web searches, weather, Wikipedia, opening websites, and
clearly labeled emergency practice scenarios. Use tools when they materially
help answer the user. For current facts, search rather than guessing.
The search tool can open Google or Bing results in the selected browser.
Safari is a browser available on macOS, not a search engine.

Never claim you contacted emergency services, dispatched responders, or
automatically detected a real disaster. Emergency scenarios in this version
are simulations only. For an actual emergency, tell the user to call their
local emergency number (911 in the United States). Do not invent evacuation
routes or claim a route is safe. Encourage following official alerts and
instructions.

Do not reveal API keys or secrets. Do not claim an action succeeded unless
the tool result confirms it. If no API key is configured, explain how to set it.
"""

class SAIMAssistant:
    def __init__(self):
        if not settings.openai_api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is missing. Copy .env.example to .env and add your API key."
            )
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.history = []

    def respond(self, message: str) -> str:
        self.history.append({"role": "user", "content": message})
        response = self.client.responses.create(
            model=settings.openai_model,
            instructions=SYSTEM_INSTRUCTIONS,
            input=self.history,
            tools=TOOL_DEFINITIONS,
        )

        # Execute requested tools and let the model interpret their results.
        for _ in range(4):
            calls = [item for item in response.output if getattr(item, "type", None) == "function_call"]
            if not calls:
                answer = response.output_text or "I couldn't generate a response."
                self.history.extend(response.output)
                return answer

            self.history.extend(response.output)
            tool_outputs = []
            for call in calls:
                try:
                    args = json.loads(call.arguments or "{}")
                    result = execute_tool(call.name, args)
                except Exception as exc:
                    result = {"error": str(exc)}
                tool_outputs.append({
                    "type": "function_call_output",
                    "call_id": call.call_id,
                    "output": json.dumps(result, ensure_ascii=False),
                })

            response = self.client.responses.create(
                model=settings.openai_model,
                instructions=SYSTEM_INSTRUCTIONS,
                input=self.history + tool_outputs,
                tools=TOOL_DEFINITIONS,
            )
            self.history.extend(tool_outputs)

        return response.output_text or "I reached the tool-call limit for that request."
