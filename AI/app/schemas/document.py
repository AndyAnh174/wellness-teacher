from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DocumentBase(BaseModel):
    filename: str
    file_type: str

class DocumentCreate(DocumentBase):
    minio_path: str

class DocumentResponse(DocumentBase):
    id: int
    upload_date: datetime
    is_processed: bool
    error_message: Optional[str] = None

    class Config:
        from_attributes = True
