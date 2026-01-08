# test_ollama_direct.py - Fixed version
import requests
import json

def test_ollama_direct():
    """Test connection and models"""
    
    # Test basic connection
    response = requests.get("http://127.0.0.1:11434/api/tags", timeout=10)
    
    if response.status_code == 200:
        models = response.json().get("models", [])
        print("✅ Connected to Ollama!")
        print(f"Available models: {[m['name'] for m in models]}")
        
        # Test each model
        for model_name in ["gemma3:4b", "llama3:latest"]:
            print(f"\n🧪 Testing {model_name}...")
            try:
                test_response = requests.post(
                    "http://127.0.0.1:11434/api/generate",
                    json={
                        "model": model_name,
                        "prompt": "Say 'Security audit' in 2 words:",
                        "stream": False,
                        "temperature": 0.3
                    },
                    timeout=30
                )
                
                if test_response.status_code == 200:
                    result = test_response.json().get("response", "").strip()
                    print(f"✅ {model_name}: '{result}'")
                else:
                    print(f"❌ {model_name}: HTTP {test_response.status_code}")
                    if test_response.text:
                        print(f"   Error: {test_response.text[:100]}")
                        
            except Exception as e:
                print(f"❌ {model_name}: {type(e).__name__}")
        
        return True
    else:
        print(f"❌ Connection failed: {response.status_code}")
        return False

if __name__ == "__main__":
    test_ollama_direct()