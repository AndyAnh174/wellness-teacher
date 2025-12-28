from minio import Minio
from datetime import timedelta
from app.core.config import settings
import io

class MinioClient:
    def __init__(self):
        self.client = Minio(
            endpoint=settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE
        )
        self.bucket = settings.MINIO_BUCKET
        self._ensure_bucket_exists()

    def _ensure_bucket_exists(self):
        if not self.client.bucket_exists(self.bucket):
            self.client.make_bucket(self.bucket)

    def upload_file(self, file_data: bytes, object_name: str, content_type: str = "application/octet-stream"):
        file_stream = io.BytesIO(file_data)
        self.client.put_object(
            bucket_name=self.bucket,
            object_name=object_name,
            data=file_stream,
            length=len(file_data),
            content_type=content_type
        )
        return object_name

    def get_presigned_url(self, object_name: str, expires_hours: int = 1) -> str:
        return self.client.get_presigned_url(
            "GET",
            self.bucket,
            object_name,
            expires=timedelta(hours=expires_hours)
        )
    
    def delete_file(self, object_name: str):
        self.client.remove_object(self.bucket, object_name)

minio_client = MinioClient()
