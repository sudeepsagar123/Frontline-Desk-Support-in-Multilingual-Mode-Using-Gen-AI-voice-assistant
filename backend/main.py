"""
Frontline Desk Support - Multilingual Voice Assistant
Main FastAPI Application Entry Point
"""

import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from prometheus_client import Counter, Histogram
import time

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Metrics
request_count = Counter(
    'fastapi_requests_total',
    'Total requests',
    ['method', 'endpoint', 'status']
)
request_duration = Histogram(
    'fastapi_request_duration_seconds',
    'Request duration in seconds',
    ['method', 'endpoint']
)

# Import routers
from routers import (
    speech_router,
    conversation_router,
    nlp_router,
    admin_router,
    health_router
)

# Event handlers
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    logger.info("🚀 Starting Frontline Desk Support Voice Assistant")
    # Initialize connections, load models, etc.
    from services.nlp_service import NLPService
    from services.speech_service import SpeechService
    
    app.state.nlp_service = NLPService()
    app.state.speech_service = SpeechService()
    
    logger.info("✅ Services initialized successfully")
    
    yield
    
    logger.info("🛑 Shutting down Frontline Desk Support Voice Assistant")
    # Cleanup code here

# Create FastAPI app
app = FastAPI(
    title="Frontline Desk Support - Voice Assistant API",
    description="Advanced multilingual voice assistant for frontline support",
    version="1.0.0",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("ALLOWED_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request tracking middleware
@app.middleware("http")
async def track_requests(request: Request, call_next):
    """Track request metrics and timing"""
    start_time = time.time()
    
    try:
        response = await call_next(request)
        duration = time.time() - start_time
        
        request_count.labels(
            method=request.method,
            endpoint=request.url.path,
            status=response.status_code
        ).inc()
        
        request_duration.labels(
            method=request.method,
            endpoint=request.url.path
        ).observe(duration)
        
        response.headers["X-Process-Time"] = str(duration)
        return response
    
    except Exception as e:
        logger.error(f"Request processing error: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )

# Include routers
app.include_router(health_router.router, prefix="/api/v1", tags=["Health"])
app.include_router(speech_router.router, prefix="/api/v1/speech", tags=["Speech"])
app.include_router(conversation_router.router, prefix="/api/v1/conversations", tags=["Conversations"])
app.include_router(nlp_router.router, prefix="/api/v1/nlp", tags=["NLP"])
app.include_router(admin_router.router, prefix="/api/v1/admin", tags=["Admin"])

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Frontline Desk Support - Voice Assistant",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
        "health": "/api/v1/health"
    }

# Error handlers
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "detail": "An unexpected error occurred",
            "type": type(exc).__name__
        }
    )

if __name__ == "__main__":
    import uvicorn
    
    port = int(os.getenv("PORT", 5000))
    host = os.getenv("HOST", "0.0.0.0")
    
    logger.info(f"🌐 Starting server on {host}:{port}")
    
    uvicorn.run(
        app,
        host=host,
        port=port,
        reload=os.getenv("ENV", "development") == "development"
    )
