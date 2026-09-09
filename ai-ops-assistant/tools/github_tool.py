import requests

def search_repos(query):
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
    response = requests.get(url)
    data = response.json()

    repos = []

    for repo in data["items"][:3]:
        repos.append({
            "name": repo["name"],
            "stars": repo["stargazers_count"],
            "description": repo["description"]
        })

    return repos
