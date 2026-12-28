import httpx

def fetch_todo(todo_id: int) -> dict:
    url = f"https://jsonplaceholder.typicode.com/todos/{todo_id}"
    response = httpx.get(url, timeout=10.0)
    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    try:
        todo = fetch_todo(1)
        if "title" not in todo:
            print("Błąd: w odpowiedzi brak pola title")
        else:
            print(todo["title"])
    except httpx.HTTPStatusError as error:
        print(f"Nie udało się pobrać todo: {error}")