"""List available LLM models."""
import os
from dotenv import load_dotenv

def list_models():
    """List available LLM models."""
    load_dotenv()
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("GOOGLE_API_KEY not configured")
        return
    
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        
        print("Available Gemini Models:")
        print("-" * 40)
        
        models = [
            "gemini-1.5-pro",
            "gemini-1.5-flash",
            "gemini-2.0-flash",
            "gemini-1.0-pro"
        ]
        
        for model in models:
            print(f"  - {model}")
        
        print("\nRecommended: gemini-1.5-pro (best for complex medical analysis)")
        
    except Exception as e:
        print(f"Error listing models: {str(e)}")

if __name__ == "__main__":
    list_models()
