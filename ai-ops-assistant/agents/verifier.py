from llm.llm_client import call_llm

VERIFY_PROMPT = """
You are a verifier agent.

Check if the output is complete and well structured.
If needed, fix formatting and return a clean final answer.
"""

def verify_output(data):
    prompt = VERIFY_PROMPT + "\nData:\n" + str(data)
    return call_llm(prompt)
