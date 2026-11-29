import httpx

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_users() -> list[dict]:

    response = httpx.get(
        f"{BASE_URL}/users",
        timeout=10.0
    )

    response.raise_for_status()

    return response.json()


def get_posts() -> list[dict]:

    response = httpx.get(
        f"{BASE_URL}/posts",
        timeout=10.0
    )

    response.raise_for_status()

    return response.json()