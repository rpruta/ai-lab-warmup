import httpx

def fetch_todo(todo_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"
    response = httpx.get(url, timeout=10.0)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    print(fetch_todo(1))