import os
import json
import re
from typing import Dict, Any, List, Optional
from dotenv import load_dotenv
from google import genai
from google.genai import types
from backend.logging import get_logger

# Load environment variables
load_dotenv()

logger = get_logger()

class LLMClient:
    """Abstraction for LLM interactions using the official Google Gen AI SDK."""
    
    def __init__(self, model: Optional[str] = None):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        self.model = model or os.getenv("GEMINI_MODEL", "gemini-1.5-pro")
        self.temperature = float(os.getenv("LLM_TEMPERATURE", "0.3"))
        
        if not self.api_key:
            logger.warning("GOOGLE_API_KEY not found in environment variables")
            print("⚠️  WARNING: GOOGLE_API_KEY not found. Please add it to your .env file.")
        else:
            # Initialize the new client
            self.client = genai.Client(api_key=self.api_key)
            print(f"✅ Google Gen AI client configured with model: {self.model}")
    
    def chat_completion(self, 
                       system_prompt: str, 
                       messages: List[Dict[str, str]], 
                       structured_output: bool = True) -> Dict[str, Any]:
        """Get chat completion from Gemini using the new SDK."""
        try:
            # Build the full prompt
            full_prompt = self._build_prompt(system_prompt, messages)
            
            # Generate content using the new SDK
            response = self.client.models.generate_content(
                model=self.model,
                contents=full_prompt,
                config=types.GenerateContentConfig(
                    temperature=self.temperature,
                    max_output_tokens=int(os.getenv("MAX_TOKENS", "500")),
                )
            )
            
            # Extract content
            content = response.text
            
            # Try to parse structured data if requested
            structured_data = {}
            if structured_output:
                try:
                    structured_data = self._extract_structured_data(content)
                except Exception as e:
                    logger.debug(f"Could not extract structured data: {str(e)}")
            
            return {
                "content": content,
                "structured_data": structured_data,
                "raw_response": response
            }
            
        except Exception as e:
            logger.error(f"Gemini API error: {str(e)}")
            return {
                "content": "I'm having trouble processing your request right now. Please try again.",
                "structured_data": {},
                "error": str(e)
            }
    
    def _build_prompt(self, system_prompt: str, messages: List[Dict[str, str]]) -> str:
        """Build a complete prompt from system prompt and message history."""
        prompt_parts = [system_prompt, "\n\n--- Conversation History ---\n"]
        
        for msg in messages:
            role = msg["role"].capitalize()
            content = msg["content"]
            prompt_parts.append(f"{role}: {content}")
        
        prompt_parts.append("\nAssistant: ")
        
        return "\n".join(prompt_parts)
    
    def _extract_structured_data(self, content: str) -> Dict[str, Any]:
        """Attempt to extract structured data from response."""
        # Look for JSON blocks
        json_pattern = r'```(?:json)?\s*\n?(.*?)\n?```'
        matches = re.findall(json_pattern, content, re.DOTALL | re.IGNORECASE)
        
        for match in matches:
            try:
                return json.loads(match.strip())
            except:
                continue
        
        # Look for any JSON-like structure
        json_start = content.find('{')
        json_end = content.rfind('}') + 1
        if json_start != -1 and json_end > json_start:
            try:
                return json.loads(content[json_start:json_end])
            except:
                pass
        
        # Fallback: extract key-value pairs using regex
        kv_pattern = r'(\w+):\s*([^\n]+)'
        matches = re.findall(kv_pattern, content)
        if matches:
            return {k.strip(): v.strip() for k, v in matches}
        
        return {}
