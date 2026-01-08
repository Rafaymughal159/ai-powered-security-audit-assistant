# test_tiny_models.py
import requests

def test_ultra_light_models():
    """Test models under 1GB for 2.4GB available memory"""
    
    # Ultra-lightweight models
    tiny_models = [
        "tinyllama:1.1b",    # ~800MB
        "qwen:0.5b",         # ~500MB  
        "stablelm2:1.6b",    # ~900MB
        "phi3:mini-q2_K",    # Quantized version ~1.2GB
        "gemma:2b-q4_0"      # Quantized ~1.5GB
    ]
    
    print(f"Testing ultra-light models for 2.4GB available memory...")
    
    for model in tiny_models:
        print(f"\n🧪 Testing {model}...")
        try:
            response = requests.post(
                "http://127.0.0.1:11434/api/generate",
                json={
                    "model": model,
                    "prompt": "Security audit",
                    "stream": False,
                    "options": {
                        "num_ctx": 1024,    # Reduce context
                        "num_predict": 100   # Short responses
                    }
                },
                timeout=15
            )
            
            if response.status_code == 200:
                result = response.json().get("response", "").strip()
                print(f"✅ {model}: WORKING - '{result[:30]}...'")
                return model
            else:
                error = response.json().get("error", "")
                if "memory" in error.lower():
                    print(f"❌ {model}: Still too large")
                else:
                    print(f"❌ {model}: {error[:50]}...")
                    
        except Exception as e:
            print(f"❌ {model}: Not available")
    
    return None

if __name__ == "__main__":
    working_model = test_ultra_light_models()
    if working_model:
        print(f"\n🎯 SUCCESS! Use this model: {working_model}")
        print(f"Update ai_engine.py with: OLLAMA_MODEL = '{working_model}'")
    else:
        print("\n❌ No tiny models work. Need to free up system memory.")