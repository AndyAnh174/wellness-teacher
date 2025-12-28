import asyncio
import httpx
import os

BASE_URL = "http://localhost:8000/api/v1"
ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "admin"

async def test_flow():
    async with httpx.AsyncClient(timeout=60.0) as client:
        print("1. Testing Login...")
        response = await client.post(f"{BASE_URL}/auth/login", data={"username": ADMIN_EMAIL, "password": ADMIN_PASSWORD})
        print(f"Login Status: {response.status_code}")
        if response.status_code != 200:
            print("❌ Login Failed")
            return
        
        token = response.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}
        print("✅ Login Success")

        print("\n2. Testing User Me...")
        response = await client.get(f"{BASE_URL}/users/me", headers=headers)
        print(f"User Me: {response.json().get('email')}")

        print("\n3. Testing Document Upload...")
        # Create dummy file
        with open("test_doc.txt", "w", encoding="utf-8") as f:
            f.write("Dự án Wellness Teacher hướng tới việc cải thiện sức khỏe tâm thần cho giáo viên. Admin là người quản lý hệ thống.")
        
        files = {"file": ("test_doc.txt", open("test_doc.txt", "rb"), "text/plain")}
        response = await client.post(f"{BASE_URL}/documents/upload", headers=headers, files=files)
        print(f"Upload Status: {response.status_code}")
        if response.status_code == 200:
            doc_id = response.json()['id']
            print(f"✅ Upload Success. Doc ID: {doc_id}")
        else:
            print(f"❌ Upload Failed: {response.text}")
            doc_id = None

        print("\n4. Testing Chat (RAG)...")
        # Allow some time for vector indexing if async (but ours is sync in request for now)
        chat_payload = {"message": "Dự án Wellness Teacher là gì?", "history": []}
        response = await client.post(f"{BASE_URL}/chat/", headers=headers, json=chat_payload)
        print(f"Chat Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Answer: {data.get('answer')}")
            print(f"✅ Sources: {len(data.get('sources'))}")
        else:
             print(f"❌ Chat Failed: {response.text}")

        # Cleanup
        if doc_id:
            print(f"\n5. Cleaning up Document {doc_id}...")
            await client.delete(f"{BASE_URL}/documents/{doc_id}", headers=headers)
            print("✅ Cleanup Request Sent")
            
        os.remove("test_doc.txt")

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_flow())
