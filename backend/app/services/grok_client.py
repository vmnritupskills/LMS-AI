import requests

# 🔐 PUT YOUR GROK API KEY HERE
GROK_API_KEY = "your_grok_api_key_here"

GROK_API_URL = "https://api.x.ai/v1/chat/completions"

def call_grok(prompt: str):
    headers = {
        "Authorization": f"Bearer {GROK_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "grok-2-latest",
        "messages": [
            {"role": "system", "content": "You are a helpful AI assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3
    }

    response = requests.post(GROK_API_URL, headers=headers, json=payload)
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]
