import requests
from src.utils.secrets import OPENROUTER_API_KEY

if not OPENROUTER_API_KEY:
    print("Ключ не найден в .env")
    exit()

print("Ключ успешно загружен")

headers = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}"
}

response = requests.get(
    "https://openrouter.ai/api/v1/key",
    headers=headers,
    timeout=15
)

if response.status_code == 200:
    print("Подключение к OpenRouter успешно!")
else:
    print("Ошибка подключения:", response.status_code)
    exit()

response = requests.get(
    "https://openrouter.ai/api/v1/models",
    headers=headers,
    timeout=15
)

response.raise_for_status()

models = response.json()["data"]

print("\nБесплатные модели с поддержкой инструментов:")

for model in models:
    if model["id"].endswith(":free"):
        if "tools" in model.get("supported_parameters", []):
            print(model["id"])