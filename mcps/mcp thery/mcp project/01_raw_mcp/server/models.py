# raw_mcp/server/models.py
import sys
from pydantic import BaseModel, Field
from datetime import datetime


class Note(BaseModel):
    id: str = Field(..., description="Primary key")
    title: str = Field(..., description="Unique title")
    content: str = Field(..., min_length=10)
    created_at: datetime
    updated_at: datetime