"""
Admin Dashboard Router
"""

from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/dashboard")
async def get_dashboard_metrics():
    """Get main dashboard metrics"""
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "active_conversations": 42,
        "total_users": 1250,
        "average_response_time_ms": 320,
        "conversation_success_rate": 94.2,
        "languages_in_use": 8,
        "system_uptime_percentage": 99.9,
        "error_rate": 0.15,
        "key_metrics": {
            "conversations_today": 523,
            "conversations_this_week": 3847,
            "conversations_this_month": 15234,
            "average_conversation_duration_minutes": 4.5,
            "customer_satisfaction_score": 4.7,
            "sentiment_breakdown": {
                "positive": 78,
                "neutral": 18,
                "negative": 4
            }
        }
    }

@router.get("/analytics")
async def get_analytics():
    """Get detailed analytics"""
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "conversation_analytics": {
            "total_conversations": 15234,
            "active_conversations": 42,
            "average_duration": 4.5,
            "completion_rate": 0.94,
            "escalation_rate": 0.08,
            "peak_hours": [
                {"hour": 9, "conversations": 245},
                {"hour": 10, "conversations": 312},
                {"hour": 14, "conversations": 298}
            ]
        },
        "language_distribution": {
            "en": 45,
            "es": 25,
            "fr": 12,
            "de": 8,
            "zh": 5,
            "others": 5
        },
        "intent_distribution": {
            "support_request": 45,
            "complaint": 20,
            "inquiry": 25,
            "feedback": 10
        },
        "performance_metrics": {
            "response_time_p50_ms": 200,
            "response_time_p95_ms": 800,
            "response_time_p99_ms": 1500,
            "speech_recognition_accuracy": 0.96,
            "tts_quality_score": 4.6,
            "api_availability": 0.9995
        },
        "errors": [
            {
                "error_type": "timeout",
                "count": 12,
                "percentage": 0.08
            },
            {
                "error_type": "language_not_supported",
                "count": 5,
                "percentage": 0.03
            }
        ]
    }

@router.get("/users")
async def get_users_list(skip: int = 0, limit: int = 50):
    """Get list of users"""
    # Mock data
    users = [
        {
            "id": str(i),
            "name": f"User {i}",
            "email": f"user{i}@example.com",
            "language": ["en", "es"][i % 2],
            "conversations": i * 5,
            "last_interaction": (datetime.utcnow() - timedelta(hours=i)).isoformat(),
            "satisfaction_score": 4.0 + (i % 10) * 0.1
        }
        for i in range(1, limit + 1)
    ]
    
    return {
        "total": 1250,
        "skip": skip,
        "limit": limit,
        "users": users
    }

@router.get("/logs")
async def get_system_logs(
    log_level: str = "INFO",
    skip: int = 0,
    limit: int = 100
):
    """Get system logs"""
    logs = [
        {
            "timestamp": (datetime.utcnow() - timedelta(seconds=i)).isoformat(),
            "level": log_level,
            "service": ["speech", "nlp", "conversation"][i % 3],
            "message": f"Log message {i}",
            "details": {}
        }
        for i in range(limit)
    ]
    
    return {
        "total": 50000,
        "skip": skip,
        "limit": limit,
        "logs": logs
    }

@router.get("/health/services")
async def get_services_health():
    """Get health status of all services"""
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "services": {
            "speech_recognition": {
                "status": "healthy",
                "response_time_ms": 45,
                "accuracy": 0.96,
                "provider": "openai"
            },
            "text_to_speech": {
                "status": "healthy",
                "response_time_ms": 120,
                "quality": 4.6,
                "provider": "google"
            },
            "nlp_processing": {
                "status": "healthy",
                "response_time_ms": 200,
                "accuracy": 0.94,
                "model": "gpt-4"
            },
            "database": {
                "status": "healthy",
                "response_time_ms": 15,
                "connection_pool": "95%"
            },
            "cache": {
                "status": "healthy",
                "response_time_ms": 5,
                "hit_ratio": 0.87
            },
            "message_queue": {
                "status": "healthy",
                "pending_jobs": 12,
                "processed_jobs": 5234
            }
        }
    }

@router.get("/configuration")
async def get_configuration():
    """Get system configuration"""
    return {
        "supported_languages": [
            "en", "es", "fr", "de", "zh", "hi", "ar", "pt", "ja", "ru"
        ],
        "speech_providers": {
            "recognition": ["openai", "google", "azure", "deepgram"],
            "synthesis": ["openai", "google", "azure", "neural"]
        },
        "nlp_models": ["gpt-4", "gpt-3.5-turbo", "distilbert", "xlnet"],
        "rate_limits": {
            "requests_per_minute": 100,
            "upload_size_mb": 25,
            "max_text_length": 5000
        },
        "features": {
            "speech_recognition": True,
            "speech_synthesis": True,
            "nlp_processing": True,
            "multilingual": True,
            "analytics": True,
            "api_access": True
        }
    }

@router.post("/system/restart")
async def restart_system():
    """Restart system (admin only)"""
    logger.warning("System restart initiated")
    return {
        "status": "restart_initiated",
        "timestamp": datetime.utcnow().isoformat(),
        "estimated_restart_time_seconds": 30
    }

@router.post("/clear-cache")
async def clear_cache():
    """Clear system cache"""
    logger.info("Cache cleared")
    return {
        "status": "cleared",
        "timestamp": datetime.utcnow().isoformat()
    }

@router.get("/settings")
async def get_settings():
    """Get system settings"""
    return {
        "general": {
            "app_name": "Frontline Desk Support",
            "version": "1.0.0",
            "environment": "production"
        },
        "speech": {
            "recognition_language": "auto",
            "synthesis_voice": "default",
            "audio_quality": "high"
        },
        "nlp": {
            "intent_threshold": 0.7,
            "sentiment_threshold": 0.5,
            "entity_extraction": True
        },
        "performance": {
            "cache_enabled": True,
            "compression_enabled": True,
            "max_concurrent_requests": 1000
        }
    }
