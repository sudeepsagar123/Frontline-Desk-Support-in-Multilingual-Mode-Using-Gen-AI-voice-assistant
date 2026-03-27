# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Step 1: Clone & Setup

```bash
# Navigate to project directory
cd "Frontline Desk Support in Multilingual Mode Using Gen-AI voice assistant"

# Copy environment file
cp .env.example .env
```

### Step 2: Configure API Keys

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=sk-...
GOOGLE_CLOUD_KEY={...}
DEEPGRAM_API_KEY=...
```

### Step 3: Start Services

```bash
# Using Docker (Recommended)
docker-compose up -d

# Wait for services to initialize (about 30 seconds)
docker-compose ps
```

### Step 4: Access the Application

| Service | URL |
|---------|-----|
| **Frontend** | http://localhost:3000 |
| **API Docs** | http://localhost:5000/docs |
| **Admin Panel** | http://localhost:3000/admin |
| **Grafana** | http://localhost:3001 (admin/admin) |

---

## 🎤 Using the Voice Assistant

### Web Interface

1. **Open** http://localhost:3000
2. **Select** your preferred language
3. **Click** "Start Listening" button
4. **Speak** your question or concern
5. **Wait** for AI response
6. **Listen** to automatic voice response

### Example Usage

```
User: "I want to track my order"
Assistant: "I'd be happy to help! What's your order number?"
User: "Order #12345"
Assistant: "Your order #12345 is on its way. Estimated delivery is tomorrow."
```

---

## 🧪 Testing the API

### 1. Check Health

```bash
curl http://localhost:5000/api/v1/health
```

### 2. Create Conversation

```bash
curl -X POST http://localhost:5000/api/v1/conversations \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "language": "en"
  }'
```

### 3. Send Message

```bash
curl -X POST http://localhost:5000/api/v1/conversations/{conversation_id}/messages \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Help with my order",
    "language": "en"
  }'
```

### 4. Get Analytics

```bash
curl http://localhost:5000/api/v1/conversations/{conversation_id}/analytics
```

---

## 🔧 Common Commands

### Docker Commands

```bash
# View logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Stop services
docker-compose stop

# Restart services
docker-compose restart backend

# Remove everything
docker-compose down -v

# Rebuild images
docker-compose build --no-cache
```

### Database Management

```bash
# Connect to PostgreSQL
docker-compose exec postgres psql -U voice_user -d voice_assistant

# View tables
\dt

# Exit
\q
```

### Backend Commands

```bash
# Install dependencies
docker-compose exec backend pip install -r requirements.txt

# Run migrations
docker-compose exec backend python migrate.py

# Seed test data
docker-compose exec backend python seed_data.py
```

---

## 🌍 Supported Languages

| Code | Language | Status |
|------|----------|--------|
| en | English | ✅ Full |
| es | Spanish | ✅ Full |
| fr | French | ✅ Full |
| de | German | ✅ Full |
| zh | Mandarin Chinese | ✅ Full |
| hi | Hindi | ✅ Full |
| ar | Arabic | ✅ Full |
| pt | Portuguese | ✅ Full |
| ja | Japanese | ✅ Full |
| ru | Russian | ✅ Full |

---

## 📊 Dashboard Features

### Real-time Metrics
- Active conversations
- Response times
- User satisfaction
- Language distribution

### Admin Controls
- System configuration
- Service monitoring
- User management
- Analytics export

---

## 🆘 Troubleshooting

### Issue: Port Already in Use

```bash
# Find process using port
lsof -i :3000
lsof -i :5000

# Kill process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Issue: Database Connection Error

```bash
# Check database status
docker-compose ps postgres

# View logs
docker-compose logs postgres

# Restart database
docker-compose restart postgres
```

### Issue: Microphone Not Working

```bash
# Check browser permissions
# Settings → Privacy → Microphone → Allow

# Grant microphone access when prompted
```

### Issue: Slow Response

```bash
# Check CPU/Memory usage
docker stats

# Check backend logs
docker-compose logs backend

# Increase resource limits in docker-compose.yml
```

---

## 🔐 Security Notes

- ⚠️ **Change default passwords** in .env file
- ⚠️ **Use HTTPS** in production
- ⚠️ **Don't commit** .env file to version control
- ⚠️ **Rotate API keys** regularly
- ⚠️ **Enable SSL** for database connections

---

## 📚 Documentation

- [Full API Reference](./docs/API.md)
- [Deployment Guide](./docs/DEPLOYMENT.md)
- [Architecture Overview](./docs/ARCHITECTURE.md)
- [Contributing Guidelines](./docs/CONTRIBUTING.md)

---

## 🤝 Getting Help

### Resources
- 📖 [Documentation](./docs)
- 💬 [GitHub Issues](https://github.com/your-repo/issues)
- 🐛 [Bug Reports](https://github.com/your-repo/issues/new)
- 💡 [Feature Requests](https://github.com/your-repo/issues/new)

### Contact
- 📧 Email: support@frontlinedesk.com
- 💼 LinkedIn: [@frontlinedesk](https://linkedin.com)
- 🐦 Twitter: [@frontlinedesk](https://twitter.com)

---

## 🎉 Next Steps

1. **Explore** the admin dashboard
2. **Configure** API keys and settings
3. **Test** with sample conversations
4. **Deploy** to production
5. **Monitor** system performance

---

**Happy Supporting! 🚀**
