import httpx

def fetch_todo(todo_id):
    response = httpx.get(f"https://jsonplaceholder.typicode.com/todos/{todo_id}")
    response.raise_for_status()
    return response.json()

print(fetch_todo(1)["title"])
