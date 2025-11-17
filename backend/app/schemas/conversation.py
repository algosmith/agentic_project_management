'''
Pydantic schemas for Conversation and Message entities.
Defines request and response models for chat-related API endpoints.
'''

from typing import Dict, List, Optional

from pydantic import Field

from .base import BaseSchema, IDSchema, TimestampSchema


class MessageCreate(BaseSchema):
    '''Schema for creating a new message in a conversation.'''
    
    content: str = Field(..., min_length=1)
    role: str = Field('user')


class MessageResponse(MessageCreate, IDSchema, TimestampSchema):
    '''Schema for message response.'''
    
    conversation_id: str
    metadata: Optional[Dict] = None


class ConversationCreate(BaseSchema):
    '''Schema for creating a new conversation.'''
    
    user_id: str
    project_id: Optional[str] = None
    title: Optional[str] = None


class ConversationResponse(IDSchema, TimestampSchema):
    '''Schema for conversation response with messages.'''
    
    user_id: str
    project_id: Optional[str] = None
    title: Optional[str] = None
    summary: Optional[str] = None
    messages: List[MessageResponse] = []


class ChatRequest(BaseSchema):
    '''Schema for chat API request.'''
    
    message: str = Field(..., min_length=1)
    conversation_id: Optional[str] = None
    project_id: Optional[str] = None


class ChatResponse(BaseSchema):
    '''Schema for chat API response.'''
    
    response: str
    conversation_id: str
    metadata: Optional[Dict] = None

