"""
Placeholder __init__ file for routers package
"""

from . import health_router
from . import speech_router
from . import conversation_router
from . import nlp_router
from . import admin_router

__all__ = [
    "health_router",
    "speech_router",
    "conversation_router",
    "nlp_router",
    "admin_router"
]
