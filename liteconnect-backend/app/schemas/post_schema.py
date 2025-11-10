"""
Post Schemas - Pydantic models for post validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class PostBase(BaseModel):
    content: str = Field(..., min_length=1, max_length=5000)
    image_url: Optional[str] = None
    is_public: bool = True

class PostCreate(PostBase):
    pass

class PostUpdate(BaseModel):
    content: Optional[str] = Field(None, min_length=1, max_length=5000)
    image_url: Optional[str] = None
    is_public: Optional[bool] = None

class PostResponse(PostBase):
    id: int
    author_id: int
    likes_count: int
    comments_count: int
    sync_status: str
    created_at: datetime
    updated_at: Optional[datetime]
    
    # Author info embedded
    author_username: Optional[str] = None
    author_display_name: Optional[str] = None
    author_avatar: Optional[str] = None
    
    class Config:
        from_attributes = True

class PostListResponse(BaseModel):
    posts: list[PostResponse]
    total: int
    page: int
    pages: int