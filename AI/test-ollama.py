import requests
import json

def test_ollama_embedding():
    url = "http://222.253.80.30:11434/api/embeddings"
    payload = {
        "model": "bge-m3:567m",
        "prompt": "Chào mừng bạn đến với dự án sức khỏe tâm thần"
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        data = response.json()
        embedding = data.get("embedding")
        
        print(f"✅ Kết nối thành công!")
        print(f"✅ Model: bge-m3:567m")
        print(f"✅ Độ dài vector: {len(embedding)}")
        print(f"✅ 5 giá trị đầu tiên: {embedding[:5]}")
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Lỗi kết nối: {e}")

if __name__ == "__main__":
    test_ollama_embedding()