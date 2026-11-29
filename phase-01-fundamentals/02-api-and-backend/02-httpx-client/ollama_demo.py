import httpx

BASE_URL = "http://localhost:11434"


def generate_response(prompt: str) -> str:

    payload = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False
    }

    response = httpx.post(
        f"{BASE_URL}/api/generate",
        json=payload,
        timeout=120.0
    )

    response.raise_for_status()

    return response.json()["response"]


def main() -> None:

    print("===== OR-AI Assistant =====")

    while True:

        prompt = input("\nYou: ")

        if prompt.lower().strip() == "exit":
            break

        result = generate_response(prompt)

        print(f"\nAI: {result}")


if __name__ == "__main__":
    main()