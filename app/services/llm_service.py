import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from app.config import Config


def generate_from_llm(prompt: str):
    if not Config.BASE_URL:
        raise ValueError("LLM_BASE_URL is not configured")
    if not Config.LLM_TOKEN:
        raise ValueError("LLM_TOKEN is not configured")

    url = f"{Config.BASE_URL.rstrip('/')}/chat/completions"
    headers = {
        "Authorization": f"Bearer {Config.LLM_TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json"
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

    session = requests.Session()
    retry = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["POST"],
        raise_on_status=False
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    try:
        response = session.post(url, headers=headers, json=data, timeout=(5, 30))
    except requests.exceptions.RequestException as exc:
        raise Exception(f"LLM Request failed: {exc}")

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    if response.status_code != 200:
        try:
            error_body = response.json()
            error_message = error_body.get("error", {}).get("message") or error_body.get("message") or response.text
        except ValueError:
            error_message = response.text

        if response.status_code == 401:
            raise Exception(
                "LLM Error 401: Unauthorized. Pastikan LLM_TOKEN valid dan akun OpenRouter Anda terdaftar. "
                f"Response: {error_message}"
            )

        raise Exception(f"LLM Error {response.status_code}: {error_message}")

    try:
        result = response.json()
    except ValueError as exc:
        raise Exception(f"Invalid JSON response from LLM: {exc}")

    if not result.get("choices") or not isinstance(result["choices"], list) or not result["choices"][0].get("message"):
        raise Exception("Unexpected LLM response format: missing choices/message")

    return result["choices"][0]["message"]["content"]