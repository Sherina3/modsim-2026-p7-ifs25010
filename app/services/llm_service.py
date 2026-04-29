import requests
from app.config import Config


def generate_from_llm(prompt: str):
    url = f"{Config.BASE_URL}/chat/completions"

    headers = {
        "Authorization": f"Bearer {Config.LLM_TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-4o-mini",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    response = requests.post(url, headers=headers, json=data)

    # 🔥 DEBUG (penting banget)
    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    if response.status_code != 200:
        raise Exception(f"LLM Error: {response.text}")

    result = response.json()

    # Ambil isi text dari OpenRouter
    return result["choices"][0]["message"]["content"]