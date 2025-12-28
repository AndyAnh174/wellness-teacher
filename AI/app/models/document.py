from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    file_type = Column(String, nullable=False) # pdf, docx, txt
    minio_path = Column(String, nullable=False)
    qdrant_id = Column(String, index=True) # UUID in Qdrant? or just use int id? Qdrant uses UUID or Int.
    # We will store points in Qdrant. A document is split into multiple points.
    # So this tracks the source file.
    
    upload_date = Column(DateTime(timezone=True), server_default=func.now())
    is_processed = Column(Boolean, default=False)
    error_message = Column(String, nullable=True)
