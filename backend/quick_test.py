# quick_test.py
import requests
response = requests.post(
    "http://127.0.0.1:11434/api/generate",
    json={"model": "phi3:mini", "prompt": "Security audit", "stream": False}
)
print(response.json())