from llm.llm_client import call_llm

PLANNER_PROMPT = """
You are a planning agent.

Convert the user task into a JSON execution plan.

Rules:
- Only return valid JSON.
- Do not explain anything.
- Available tools: github, weather.

Format:
{
  "steps": [
    {
      "tool": "github",
      "action": "search_repo",
      "query": "AI"
    },
    {
      "tool": "weather",
      "action": "get_weather",
      "city": "Hyderabad"
    }
  ]
}
"""

def create_plan(user_input):
    prompt = PLANNER_PROMPT + "\nUser Task: " + user_input
    response = call_llm(prompt)
    return response
