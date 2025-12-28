from pydantic import BaseModel

class StatsResponse(BaseModel):
    total_users: int
    total_documents: int
    active_users: int
