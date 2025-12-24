import requests

urls = [
    "https://google.com",
    "https://github.com"
]

for url in urls:
    try:
        response = requests.get(url, timeout=5)
        print(f"{url} -> {response.status_code}")
    except requests.exceptions.RequestException:
        print(f"{url} -> DOWN")
