import httpx
from typing import List, Dict, Any, AsyncGenerator
import json
import asyncio
from google import genai
from app.core.config import settings

class AIClient:
    def __init__(self):
        # Embedding Config (Remote Ollama)
        self.embedding_base_url = settings.OLLAMA_BASE_URL
        self.embedding_model = settings.EMBEDDING_MODEL
        
        # Function Config (Local Ollama)
        self.function_base_url = settings.FUNCTION_OLLAMA_URL
        self.function_model = settings.FUNCTION_MODEL
        
        # Chat Config (Google GenAI)
        self.chat_api_key = settings.CHAT_API_KEY
        self.chat_model = settings.CHAT_MODEL
        
        # Initialize Google GenAI Client
        self.google_client = genai.Client(api_key=self.chat_api_key)

    async def get_embedding(self, text: str) -> List[float]:
        """Generate embedding using self-hosted Ollama."""
        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                # Ollama Embedding API
                response = await client.post(
                    f"{self.embedding_base_url}/api/embeddings",
                    json={"model": self.embedding_model, "prompt": text}
                )
                response.raise_for_status()
                return response.json().get("embedding", [])
            except httpx.HTTPError as e:
                print(f"Embedding Error: {e}")
                return []

    async def chat(self, messages: List[Dict[str, str]], stream: bool = False) -> Dict[str, Any] | AsyncGenerator:
        """Chat with Google GenAI SDK (Synchronous wrapped in Async)."""
        
        # Convert OpenAI format messages to Google GenAI format if needed.
        # But for 'generate_content', we usually pass a prompt string or list of contents.
        # Simple conversion: concatenate messages for now or use the prompt structure.
        # Let's verify what 'contents' expects. It usually takes a string or list of parts.
        
        # Construct prompt from messages
        prompt_text = ""
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "system":
                prompt_text += f"System: {content}\n"
            elif role == "user":
                prompt_text += f"User: {content}\n"
            elif role == "assistant":
                prompt_text += f"Assistant: {content}\n"
        
        prompt_text += "Assistant: "

        # Since SDK is sync, run in threadpool
        try:
            response = await asyncio.to_thread(
                self.google_client.models.generate_content,
                model=self.chat_model,
                contents=prompt_text
            )
            
            # Return uniform dictionary structure as expected by service
            return {"message": {"content": response.text}}
            
        except Exception as e:
            print(f"Google GenAI Error: {e}")
            return {"error": str(e)}

ai_client = AIClient()
