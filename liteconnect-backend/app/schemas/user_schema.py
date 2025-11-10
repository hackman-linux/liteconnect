"""
User Schemas - Pydantic models for request/response validation
"""
from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
import re

class UserBase(BaseModel):
    phone_number: str = Field(..., min_length=10, max_length=20)
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    display_name: Optional[str] = Field(None, max_length=100)
    bio: Optional[str] = Field(None, max_length=500)
    
    @validator('phone_number')
    def validate_phone(cls, v):
        # Basic phone validation (customize for your region)
        if not re.match(r'^\+?[1-9]\d{9,14}$', v):
            raise ValueError('Invalid phone number format')
        return v

class UserCreate(UserBase):
    password: str = Field(..., min_length=6, max_length=100)

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=50)
    display_name: Optional[str] = None
    bio: Optional[str] = None
    avatar_url: Optional[str] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    phone_verified: bool
    avatar_url: Optional[str]
    created_at: datetime
    last_seen: Optional[datetime]
    
    class Config:
        from_attributes = True

class UserLogin(BaseModel):
    phone_number: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserResponse