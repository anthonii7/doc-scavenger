import datetime

import requests

URL = "https://api.github.com/search/repositories"
HEADERS = {"Accept": "application/vnd.github+json"}
PARAMS = {
    "q": "org:google",
    "sort": "stars",
    "order": "desc",
    "per_page": 3,
}

response = requests.get(URL, headers=HEADERS, params=PARAMS, timeout=10)
print(f"GET {response.url}")
print(f"Status: {response.status_code}\n")

if response.status_code == 200:
    for i, repo in enumerate(response.json()["items"], start=1):
        print(f"{i}. {repo['name']}")
        print(f"   Description: {repo['description'] or 'No description'}")
        print(f"   Stars: {repo['stargazers_count']:,}")
        print(f"   Language: {repo['language'] or 'Not listed'}\n")
else:
    print(f"Request failed: {response.json().get('message')}\n")

print("=== Rate Limit ===")
print(f"Limit: {response.headers.get('X-RateLimit-Limit', 'N/A')}")
print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")
reset_timestamp = response.headers.get("X-RateLimit-Reset")
if reset_timestamp:
    reset_time = datetime.datetime.fromtimestamp(int(reset_timestamp))
    print(f"Resets at: {reset_time.strftime('%H:%M:%S')}")
