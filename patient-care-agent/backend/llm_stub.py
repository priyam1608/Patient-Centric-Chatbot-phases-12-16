"""LLM Stub for testing without API."""
from typing import Dict, Any, List

class LLMStub:
    """Stub LLM for testing phase logic without external API calls."""
    
    def __init__(self):
        self.call_count = 0
    
    def chat_completion(self, 
                       system_prompt: str,
                       messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """Return a stub response."""
        self.call_count += 1
        return {
            "content": "Stub response from LLM",
            "status": "success",
            "call_number": self.call_count
        }
