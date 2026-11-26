models = [
    {
        "name": "Qwen",
        "provider": "Alibaba",
        "parameters": "3B",
        "is_local": True
    },
    {
        "name": "Llama",
        "provider": "Meta",
        "parameters": "3B",
        "is_local": True
    },
    {
        "name": "GPT-4o",
        "provider": "OpenAI",
        "parameters": None,
        "is_local": False
    }
]

print("===== OR-AI Model Registry =====")

print("First model:", models[0]["name"])
print("Third model provider:", models[2]["provider"])
print("Total models:", len(models))

print("\nAll Models:")

for i, model in enumerate(models, start=1):
    print(f"{i}: {model['name']}")


