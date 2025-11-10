"""
Message Schemas - Pydantic models for message validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class MessageBase(BaseModel):
    content: str = Field(..., min_length=1, max_length=2000)

class MessageCreate(MessageBase):
    receiver_id: int
    client_temp_id: Optional[str] = None  # For offline tracking

class MessageUpdate(BaseModel):
    is_read: bool

class MessageResponse(MessageBase):
    id: int
    sender_id: int
    receiver_id: int
    is_read: bool
    delivered: bool
    sync_status: str
    created_at: datetime
    read_at: Optional[datetime]
    client_temp_id: Optional[str]
    
    # Sender info
    sender_username: Optional[str] = None
    sender_display_name: Optional[str] = None
    sender_avatar: Optional[str] = None
    
    class Config:
        from_attributes = True

class ConversationResponse(BaseModel):
    user_id: int
    username: Optional[str]
    display_name: Optional[str]
    avatar_url: Optional[str]
    last_message: Optional[MessageResponse]
    unread_count: int

class MessageListResponse(BaseModel):
    messages: list[MessageResponse]
    total: int
    page: int