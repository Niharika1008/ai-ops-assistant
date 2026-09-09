from tools.github_tool import search_repos
from tools.weather_tool import get_weather

def execute_plan(plan):
    results = []

    for step in plan["steps"]:

        if step["tool"] == "github":
            data = search_repos(step["query"])
            results.append({"github": data})

        elif step["tool"] == "weather":
            data = get_weather(step["city"])
            results.append({"weather": data})

    return results
