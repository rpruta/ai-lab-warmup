import httpx

response = httpx.get("https://jsonplaceholder.typicode.com/todos/1")
response.raise_for_status()

print(response.status_code)
print(response.json()["title"])
