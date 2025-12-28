import uuid
import json
from typing import List
from app.core.ai_client import ai_client
from app.core.qdrant_client import qdrant_client
from app.core.redis_client import redis_client
from app.schemas.chat import ChatRequest, ChatResponse, Source

class ChatService:
    async def chat(self, request: ChatRequest, user_id: int) -> ChatResponse:
        conversation_id = request.conversation_id or str(uuid.uuid4())
        
        # 1. Retrieve Context from Qdrant
        query_vector = await ai_client.get_embedding(request.message)
        search_results = qdrant_client.search(query_vector, limit=5)
        
        context_text = ""
        sources = []
        
        seen_files = set()
        
        for hit in search_results:
            # Payload structure defined in document_service
            # payload={"doc_id", "filename", "text", "chunk_index"}
            payload = hit.payload
            if not payload:
                continue
                
            filename = payload.get("filename", "Unknown")
            text_chunk = payload.get("text", "")
            
            # Simple context build
            context_text += f"SOURCE: {filename}\nCONTENT: {text_chunk}\n\n"
            
            if filename not in seen_files: # Simple dedup for sources list
                sources.append(Source(
                    filename=filename, 
                    chunk_text=text_chunk[:100] + "...", 
                    score=hit.score
                ))
                seen_files.add(filename)

        # 2. Build Prompt
        system_prompt = (
            "Bạn là một trợ lý AI thông minh chuyên về sức khỏe cộng đồng. "
            "Hãy trả lời câu hỏi của người dùng dựa trên thông tin được cung cấp trong phần CONTEXT dưới đây. "
            "Nếu thông tin không có trong CONTEXT, hãy nói rằng bạn không tìm thấy thông tin trong tài liệu. "
            "Trích dẫn nguồn (tên file) nếu có thể.\n\n"
            f"CONTEXT:\n{context_text}"
        )
        
        # 3. Get Chat History (Optional: simple version fetches from Redis or Uses Request)
        # For now, let's just use the current message + context. 
        # Enhancment: Fetch recent N messages from Redis for conversation_id
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": request.message}
        ]

        # 4. Call AI Model
        response_data = await ai_client.chat(messages, stream=False)
        
        # Handle response format (depends on API)
        # OpenAI/Groq usually: choices[0].message.content
        # Local Ollama: message.content
        # Let's normalize generic response
        answer = ""
        if isinstance(response_data, dict):
            if "choices" in response_data: # OpenAI format
                answer = response_data["choices"][0]["message"]["content"]
            elif "message" in response_data: # Ollama format
                answer = response_data["message"]["content"]
            elif "content" in response_data: # Anthropic like?
                answer = response_data["content"]
            else:
                answer = str(response_data) # Fallback

        # 5. Save History to Redis (Async)
        # Key: chat:{user_id}:{conversation_id}
        # Value: List of messages
        # We append simple JSON objects
        redis_key = f"chat:{user_id}:{conversation_id}"
        
        # await redis_client.lpush(redis_key, ...) # Implement specific redis list logic if needed
        # For simple demo, we just return
        
        return ChatResponse(
            answer=answer,
            sources=sources,
            conversation_id=conversation_id
        )

chat_service = ChatService()
