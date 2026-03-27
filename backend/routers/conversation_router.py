"""
Conversation Management Router
"""

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List
import uuid
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

class Message(BaseModel):
    """Message model"""
    role: str  # user, assistant, system
    content: str
    timestamp: Optional[str] = None
    language: Optional[str] = "en"

class ConversationCreate(BaseModel):
    """Create conversation request"""
    user_id: str
    language: str = "en"
    metadata: Optional[dict] = None

class ConversationUpdate(BaseModel):
    """Update conversation request"""
    language: Optional[str] = None
    status: Optional[str] = None

class MessageCreate(BaseModel):
    """Create message request"""
    content: str
    language: str = "en"

class ConversationResponse(BaseModel):
    """Conversation response"""
    id: str
    user_id: str
    language: str
    messages: List[Message]
    status: str
    created_at: str
    updated_at: str

# In-memory storage (use database in production)
conversations = {}

@router.post("/", response_model=ConversationResponse)
async def create_conversation(request: ConversationCreate):
    """Create a new conversation"""
    try:
        conversation_id = str(uuid.uuid4())
        
        conversation = {
            "id": conversation_id,
            "user_id": request.user_id,
            "language": request.language,
            "messages": [],
            "status": "active",
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
            "metadata": request.metadata or {}
        }
        
        conversations[conversation_id] = conversation
        logger.info(f"Created conversation {conversation_id}")
        
        return conversation
    
    except Exception as e:
        logger.error(f"Conversation creation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to create conversation")

@router.get("/{conversation_id}", response_model=ConversationResponse)
async def get_conversation(conversation_id: str):
    """Get conversation by ID"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    return conversations[conversation_id]

@router.post("/{conversation_id}/messages")
async def add_message(conversation_id: str, message: MessageCreate):
    """Add message to conversation"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    try:
        conversation = conversations[conversation_id]
        
        user_message = Message(
            role="user",
            content=message.content,
            language=message.language,
            timestamp=datetime.utcnow().isoformat()
        )
        
        conversation["messages"].append(user_message.model_dump())
        
        # TODO: Call NLP service to generate AI response
        ai_response = Message(
            role="assistant",
            content="AI response goes here",
            language=message.language,
            timestamp=datetime.utcnow().isoformat()
        )
        
        conversation["messages"].append(ai_response.model_dump())
        conversation["updated_at"] = datetime.utcnow().isoformat()
        
        return {
            "user_message": user_message,
            "ai_response": ai_response
        }
    
    except Exception as e:
        logger.error(f"Message creation error: {str(e)}")
        raise HTTPException(status_code=500, detail="Failed to add message")

@router.get("/{conversation_id}/messages")
async def get_messages(
    conversation_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100)
):
    """Get messages from conversation"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    conversation = conversations[conversation_id]
    messages = conversation["messages"][skip:skip + limit]
    
    return {
        "conversation_id": conversation_id,
        "total": len(conversation["messages"]),
        "skip": skip,
        "limit": limit,
        "messages": messages
    }

@router.put("/{conversation_id}")
async def update_conversation(conversation_id: str, request: ConversationUpdate):
    """Update conversation"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    conversation = conversations[conversation_id]
    
    if request.language:
        conversation["language"] = request.language
    if request.status:
        conversation["status"] = request.status
    
    conversation["updated_at"] = datetime.utcnow().isoformat()
    
    return conversation

@router.delete("/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete conversation"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    del conversations[conversation_id]
    
    return {"status": "deleted", "conversation_id": conversation_id}

@router.get("/{conversation_id}/analytics")
async def get_conversation_analytics(conversation_id: str):
    """Get conversation analytics"""
    if conversation_id not in conversations:
        raise HTTPException(status_code=404, detail="Conversation not found")
    
    conversation = conversations[conversation_id]
    
    return {
        "conversation_id": conversation_id,
        "message_count": len(conversation["messages"]),
        "duration": "5 minutes",
        "language": conversation["language"],
        "sentiment": "positive",
        "intents": ["greeting", "support_request"],
        "entities": ["product", "issue"],
        "satisfaction_score": 4.5
    }
