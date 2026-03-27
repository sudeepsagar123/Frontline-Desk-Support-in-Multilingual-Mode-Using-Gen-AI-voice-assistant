"""
Conversation Database Models
"""

from datetime import datetime
from typing import Optional
import uuid

class Conversation:
    """Conversation model"""
    
    def __init__(
        self,
        user_id: str,
        language: str = "en",
        metadata: Optional[dict] = None
    ):
        self.id = str(uuid.uuid4())
        self.user_id = user_id
        self.language = language
        self.messages = []
        self.status = "active"
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.metadata = metadata or {}
        
        # Analytics
        self.total_turns = 0
        self.sentiment = None
        self.intent = None
        self.satisfaction_score = None

class ConversationMessage:
    """Message model"""
    
    def __init__(
        self,
        role: str,
        content: str,
        language: str = "en"
    ):
        self.id = str(uuid.uuid4())
        self.role = role
        self.content = content
        self.language = language
        self.timestamp = datetime.utcnow()
        
        # Metadata
        self.sentiment = None
        self.intent = None
        self.entities = []
        self.confidence = 0.0
        self.processing_time_ms = 0

class User:
    """User model"""
    
    def __init__(
        self,
        email: str,
        name: str,
        preferred_language: str = "en"
    ):
        self.id = str(uuid.uuid4())
        self.email = email
        self.name = name
        self.preferred_language = preferred_language
        self.created_at = datetime.utcnow()
        self.last_interaction = None
        
        # Preferences
        self.settings = {}
        self.notification_enabled = True
