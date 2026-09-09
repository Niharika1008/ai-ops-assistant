import json
from agents.planner import create_plan
from agents.executor import execute_plan
from agents.verifier import verify_output

user_input = input("Enter task: ")

plan_text = create_plan(user_input)

plan = json.loads(plan_text)

results = execute_plan(plan)

final_output = verify_output(results)

print("\nFinal Output:\n")
print(final_output)
