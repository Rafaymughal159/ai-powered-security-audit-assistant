# model_manager.py - Intelligent model selection
import requests
import psutil

class SmartModelManager:
    def __init__(self):
        self.models = {
            "tinyllama:1.1b": {"size_gb": 0.6, "speed": "fast", "quality": "basic"},
            "phi3:mini": {"size_gb": 2.2, "speed": "medium", "quality": "good"},
            "mistral:7b-instruct-q4_K_M": {"size_gb": 4.4, "speed": "slow", "quality": "excellent"}
        }
    
    def get_optimal_model(self):
        """Select best model based on available memory"""
        available_memory = psutil.virtual_memory().available / (1024**3)  # GB
        
        if available_memory > 3.0:
            return "phi3:mini"
        else:
            return "tinyllama:1.1b"
    
    def get_model_recommendations(self):
        """Provide model recommendations based on system specs"""
        available_memory = psutil.virtual_memory().available / (1024**3)
        
        return {
            "current_memory_gb": round(available_memory, 2),
            "recommended_model": self.get_optimal_model(),
            "alternatives": [
                {"model": "tinyllama:1.1b", "pros": ["Fast", "Reliable", "Low memory"], "cons": ["Basic analysis"]},
                {"model": "phi3:mini", "pros": ["Better analysis", "Good balance"], "cons": ["Slower", "More memory"]}
            ]
        }