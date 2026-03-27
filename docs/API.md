# API Reference

## Overview

The Frontline Desk Support Voice Assistant API is a RESTful API designed to handle multilingual voice interactions with AI-powered intent recognition and response generation.

## Base URL

```
http://localhost:5000/api/v1
```

## Authentication

All API requests (except health endpoints) require a JWT token in the Authorization header:

```
Authorization: Bearer <token>
```

## Response Format

All responses follow this format:

```json
{
  "status": "success|error",
  "data": { ... },
  "timestamp": "2024-01-01T00:00:00Z"
}
```

---

## Endpoints

### Health Check

#### Get Health Status
```
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T00:00:00Z",
  "service": "Frontline Desk Support Voice Assistant"
}
```

---

### Speech Processing

#### Transcribe Audio
```
POST /speech/transcribe
Content-Type: multipart/form-data
```

**Parameters:**
- `file` (required): Audio file (WAV, MP3, OGG, FLAC, M4A)
- `language` (optional): Language code (default: "en")
- `detect_language` (optional): Auto-detect language (default: false)

**Response:**
```json
{
  "text": "What is the status of my order?",
  "language": "en",
  "confidence": 0.95,
  "duration": 15.5
}
```

#### Synthesize Speech
```
POST /speech/synthesize
Content-Type: application/json
```

**Request Body:**
```json
{
  "text": "Your order has been shipped",
  "language": "en",
  "voice": "default",
  "rate": 1.0
}
```

**Response:**
```json
{
  "audio_url": "/audio/synthesized_12345.mp3",
  "duration": 8.5,
  "language": "en"
}
```

#### Get Supported Languages
```
GET /speech/languages
```

**Response:**
```json
[
  {
    "code": "en",
    "name": "English",
    "native_name": "English"
  },
  {
    "code": "es",
    "name": "Spanish",
    "native_name": "Español"
  },
  ...
]
```

---

### Conversations

#### Create Conversation
```
POST /conversations
Content-Type: application/json
```

**Request Body:**
```json
{
  "user_id": "user123",
  "language": "en",
  "metadata": {
    "department": "support"
  }
}
```

**Response:**
```json
{
  "id": "conv_12345",
  "user_id": "user123",
  "language": "en",
  "messages": [],
  "status": "active",
  "created_at": "2024-01-01T00:00:00Z"
}
```

#### Get Conversation
```
GET /conversations/{conversation_id}
```

**Response:**
```json
{
  "id": "conv_12345",
  "user_id": "user123",
  "language": "en",
  "messages": [...],
  "status": "active"
}
```

#### Add Message to Conversation
```
POST /conversations/{conversation_id}/messages
Content-Type: application/json
```

**Request Body:**
```json
{
  "content": "I want to track my order",
  "language": "en"
}
```

**Response:**
```json
{
  "user_message": {
    "role": "user",
    "content": "I want to track my order",
    "timestamp": "2024-01-01T00:00:00Z"
  },
  "ai_response": {
    "role": "assistant",
    "content": "I can help you track your order. What's your order number?",
    "timestamp": "2024-01-01T00:00:01Z"
  }
}
```

#### Get Conversation Analytics
```
GET /conversations/{conversation_id}/analytics
```

**Response:**
```json
{
  "conversation_id": "conv_12345",
  "message_count": 12,
  "duration": "5 minutes",
  "language": "en",
  "sentiment": "positive",
  "intents": ["tracking", "support_request"],
  "satisfaction_score": 4.5
}
```

---

### NLP Processing

#### Detect Intent
```
POST /nlp/intent
Content-Type: application/json
```

**Request Body:**
```json
{
  "text": "I need help with my order",
  "language": "en"
}
```

**Response:**
```json
{
  "text": "I need help with my order",
  "primary_intent": {
    "name": "support_request",
    "confidence": 0.92
  },
  "alternative_intents": [
    {"name": "inquiry", "confidence": 0.05}
  ]
}
```

#### Analyze Sentiment
```
POST /nlp/sentiment
Content-Type: application/json
```

**Request Body:**
```json
{
  "text": "I'm very happy with your service",
  "language": "en"
}
```

**Response:**
```json
{
  "sentiment": "positive",
  "confidence": 0.95,
  "scores": {
    "positive": 0.95,
    "neutral": 0.03,
    "negative": 0.02
  },
  "emotion": "satisfied"
}
```

#### Extract Entities
```
POST /nlp/entities
Content-Type: application/json
```

**Request Body:**
```json
{
  "text": "My order #12345 from Amazon hasn't arrived",
  "language": "en"
}
```

**Response:**
```json
{
  "entities": [
    {
      "text": "12345",
      "type": "ORDER_NUMBER",
      "confidence": 0.99
    },
    {
      "text": "Amazon",
      "type": "COMPANY",
      "confidence": 0.98
    }
  ]
}
```

---

### Admin Dashboard

#### Get Dashboard Metrics
```
GET /admin/dashboard
```

**Response:**
```json
{
  "active_conversations": 42,
  "total_users": 1250,
  "average_response_time_ms": 320,
  "conversation_success_rate": 94.2,
  "languages_in_use": 8
}
```

#### Get System Analytics
```
GET /admin/analytics
```

Returns comprehensive system analytics including conversation patterns, performance metrics, and error tracking.

#### Get Service Health
```
GET /admin/health/services
```

Returns health status of all backend services (speech, NLP, database, cache, etc.).

---

## Error Codes

| Code | Message | Description |
|------|---------|-------------|
| 400 | Bad Request | Invalid request parameters |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Server error |

## Rate Limiting

- **Limit**: 100 requests per minute per API key
- **Header**: `X-RateLimit-Remaining: 99`

## Webhooks

POST events are available for:
- Conversation completed
- User escalated to agent
- High priority issue detected

---

## SDKs

### Python
```bash
pip install frontline-voice-assistant
```

### JavaScript/Node.js
```bash
npm install frontline-voice-assistant
```

---

## Examples

### Full Conversation Flow

```bash
# 1. Create conversation
curl -X POST http://localhost:5000/api/v1/conversations \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user123",
    "language": "en"
  }'

# 2. Add message
curl -X POST http://localhost:5000/api/v1/conversations/conv_12345/messages \
  -H "Content-Type: application/json" \
  -d '{
    "content": "I want to track my order",
    "language": "en"
  }'

# 3. Get analytics
curl http://localhost:5000/api/v1/conversations/conv_12345/analytics
```

---

## Support

For API support, contact: api-support@frontlinedesk.com
