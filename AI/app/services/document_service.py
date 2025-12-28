import uuid
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import UploadFile, HTTPException

from app.models.document import Document
from app.core.minio_client import minio_client
from app.core.qdrant_client import qdrant_client
from app.core.ai_client import ai_client
from app.schemas.document import DocumentCreate

# Text Parsers
import pypdf
import docx
import io

class DocumentService:
    async def upload_and_process(self, db: AsyncSession, file: UploadFile):
        # 1. Upload to MinIO
        content = await file.read()
        file_ext = file.filename.split('.')[-1].lower()
        object_name = f"{uuid.uuid4()}.{file_ext}"
        
        try:
            minio_client.upload_file(content, object_name, content_type=file.content_type)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to upload to storage: {str(e)}")

        # 2. Extract Text
        text_content = self._extract_text(content, file_ext)
        if not text_content:
             # Just create record but mark error? Or fail?
             # For now fail valid processing but save record?
             pass 

        # 3. Create DB Record
        db_doc = Document(
            filename=file.filename,
            file_type=file_ext,
            minio_path=object_name,
            is_processed=False
        )
        db.add(db_doc)
        await db.commit()
        await db.refresh(db_doc)

        try:
            # 4. Chunking
            chunks = self._chunk_text(text_content)
            
            # 5. Embedding & Upsert to Qdrant in batches
            points = []
            for i, chunk in enumerate(chunks):
                vector = await ai_client.get_embedding(chunk)
                if not vector:
                    continue
                
                point_id = str(uuid.uuid4())
                points.append({
                    "id": point_id,
                    "vector": vector,
                    "payload": {
                        "doc_id": db_doc.id,
                        "filename": file.filename,
                        "text": chunk,
                        "chunk_index": i
                    }
                })
            
            if points:
                # Upsert to Qdrant
                from qdrant_client.models import PointStruct
                q_points = [PointStruct(**p) for p in points]
                qdrant_client.upsert_vectors(q_points)

            # 6. Update Status
            db_doc.is_processed = True
            await db.commit()
            
        except Exception as e:
            db_doc.error_message = str(e)
            await db.commit()
            raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")

        return db_doc

    def _extract_text(self, file_content: bytes, file_ext: str) -> str:
        text = ""
        try:
            if file_ext == "pdf":
                pdf_reader = pypdf.PdfReader(io.BytesIO(file_content))
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
            elif file_ext in ["docx", "doc"]:
                doc = docx.Document(io.BytesIO(file_content))
                for para in doc.paragraphs:
                    text += para.text + "\n"
            elif file_ext == "txt":
                text = file_content.decode("utf-8")
        except Exception as e:
            print(f"Error extracting text: {e}")
            return ""
        return text

    def _chunk_text(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
        # Simple recursive splitting or just fixed size
        # Better: split by sentences/paragraphs then combine.
        # For simplicity: fixed size with overlap
        words = text.split()
        chunks = []
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            chunks.append(chunk)
        return chunks

    async def get_all(self, db: AsyncSession):
         result = await db.execute(select(Document).order_by(Document.upload_date.desc()))
         return result.scalars().all()

    async def delete(self, db: AsyncSession, doc_id: int):
        # 1. Get Doc
        doc = await db.get(Document, doc_id)
        if not doc:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # 2. Delete from MinIO
        try:
            minio_client.delete_file(doc.minio_path)
        except Exception as e:
            print(f"Warning: Failed to delete from MinIO: {e}")

        # 3. Delete from Qdrant
        # We need to delete points where payload.doc_id == doc.id
        # Qdrant delete by filter
        from qdrant_client.models import Filter, FieldCondition, MatchValue
        try:
             qdrant_client.client.delete(
                collection_name=qdrant_client.collection_name,
                points_selector=Filter(
                    must=[
                        FieldCondition(
                            key="doc_id",
                            match=MatchValue(value=doc.id)
                        )
                    ]
                )
            )
        except Exception as e:
             print(f"Warning: Failed to delete from Qdrant: {e}")

        # 4. Delete from DB
        await db.delete(doc)
        await db.commit()
        return {"status": "success", "id": doc_id}

document_service = DocumentService()
