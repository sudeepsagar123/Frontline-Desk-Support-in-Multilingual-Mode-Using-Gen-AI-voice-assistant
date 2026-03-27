# Deployment Guide

## Prerequisites

- Docker & Docker Compose
- AWS/GCP/Azure account (for cloud deployment)
- Git
- Domain name (for production)
- SSL certificate

## Development Deployment

### 1. Local Setup

```bash
# Clone repository
git clone <repo-url>
cd "Frontline Desk Support in Multilingual Mode Using Gen-AI voice assistant"

# Create .env file
cp .env.example .env

# Update API keys in .env
# - OPENAI_API_KEY
# - GOOGLE_CLOUD_KEY
# - etc.

# Start services
docker-compose up -d

# Verify services
docker-compose ps
```

### 2. Database Setup

```bash
# Run migrations
docker-compose exec backend python migrate.py

# Create test data
docker-compose exec backend python seed_data.py
```

### 3. Access Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:5000
- Admin Dashboard: http://localhost:3000/admin
- Grafana: http://localhost:3001
- Prometheus: http://localhost:9090

---

## Production Deployment

### AWS Deployment (ECS)

#### 1. Push Images to ECR

```bash
# Login to ECR
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Build and push images
docker build -t voice-assistant-backend ./backend
docker tag voice-assistant-backend:latest \
  <account-id>.dkr.ecr.us-east-1.amazonaws.com/voice-assistant-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/voice-assistant-backend:latest

# Repeat for frontend
```

#### 2. Create RDS Database

```bash
aws rds create-db-instance \
  --db-instance-identifier voice-assistant-db \
  --db-instance-class db.t3.micro \
  --engine postgres \
  --master-username voice_user \
  --master-user-password <strong-password> \
  --allocated-storage 20 \
  --engine-version 14.7
```

#### 3. Create ElastiCache Redis

```bash
aws elasticache create-cache-cluster \
  --cache-cluster-id voice-assistant-cache \
  --cache-node-type cache.t3.micro \
  --engine redis \
  --num-cache-nodes 1 \
  --engine-version 7.0
```

#### 4. Deploy to ECS

```bash
# Create ECS cluster
aws ecs create-cluster --cluster-name voice-assistant

# Register task definitions
aws ecs register-task-definition --cli-input-json file://task-definition.json

# Create service
aws ecs create-service \
  --cluster voice-assistant \
  --service-name voice-assistant-api \
  --task-definition voice-assistant-backend \
  --desired-count 2 \
  --launch-type FARGATE \
  --network-configuration "awsvpcConfiguration={subnets=[subnet-xxx],securityGroups=[sg-xxx]}"
```

### Google Cloud Deployment (Cloud Run)

#### 1. Push Images to Artifact Registry

```bash
gcloud auth configure-docker us-central1-docker.pkg.dev

docker build -t us-central1-docker.pkg.dev/<project>/voice-assistant/backend:latest ./backend
docker push us-central1-docker.pkg.dev/<project>/voice-assistant/backend:latest
```

#### 2. Create Cloud SQL Instance

```bash
gcloud sql instances create voice-assistant-db \
  --database-version=POSTGRES_14 \
  --tier=db-f1-micro \
  --region=us-central1
```

#### 3. Deploy to Cloud Run

```bash
gcloud run deploy voice-assistant-backend \
  --image us-central1-docker.pkg.dev/<project>/voice-assistant/backend:latest \
  --platform managed \
  --region us-central1 \
  --set-env-vars DATABASE_URL="postgresql://user:pass@host/db" \
  --memory 512Mi \
  --cpu 1 \
  --allow-unauthenticated
```

### Azure Deployment (Container Instances)

#### 1. Create Azure Container Registry

```bash
az acr create --resource-group myResourceGroup \
  --name voiceassistantacr --sku Basic
```

#### 2. Push Images

```bash
az acr build --registry voiceassistantacr \
  --image voice-assistant:latest ./backend
```

#### 3. Deploy Container Instances

```bash
az container create \
  --resource-group myResourceGroup \
  --name voice-assistant \
  --image voiceassistantacr.azurecr.io/voice-assistant:latest \
  --cpu 1 --memory 1 \
  --environment-variables \
    DATABASE_URL="postgresql://..." \
    REDIS_URL="redis://..."
```

---

## Kubernetes Deployment

### 1. Create Deployment Files

```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: voice-assistant-backend
spec:
  replicas: 3
  selector:
    matchLabels:
      app: voice-assistant-backend
  template:
    metadata:
      labels:
        app: voice-assistant-backend
    spec:
      containers:
      - name: backend
        image: voice-assistant:latest
        ports:
        - containerPort: 5000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: voice-secrets
              key: database-url
        resources:
          requests:
            cpu: "500m"
            memory: "512Mi"
          limits:
            cpu: "1000m"
            memory: "1Gi"
```

### 2. Deploy to Kubernetes

```bash
# Create secrets
kubectl create secret generic voice-secrets \
  --from-literal=database-url="postgresql://..."

# Deploy
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
kubectl apply -f ingress.yaml

# Check status
kubectl get deployments
kubectl get pods
kubectl get svc
```

---

## SSL/TLS Configuration

### Let's Encrypt with Nginx

```nginx
server {
    listen 443 ssl http2;
    server_name api.voiceassistant.com;

    ssl_certificate /etc/letsencrypt/live/api.voiceassistant.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.voiceassistant.com/privkey.pem;

    location / {
        proxy_pass http://backend:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

---

## Monitoring & Logging

### Prometheus Setup

```yaml
# prometheus.yml
global:
  scrape_interval: 15s

scrape_configs:
  - job_name: 'voice-assistant'
    static_configs:
      - targets: ['localhost:8001']
```

### ELK Stack Integration

```yaml
# logstash.conf
input {
  http {
    port => 5000
  }
}

output {
  elasticsearch {
    hosts => ["elasticsearch:9200"]
  }
}
```

---

## Scaling

### Horizontal Scaling

```bash
# Scale backend replicas
docker-compose up -d --scale backend=3

# Or with Kubernetes
kubectl scale deployment voice-assistant-backend --replicas=3
```

### Database Connection Pooling

```python
# In config.py
DATABASE_POOL_SIZE = 20
DATABASE_POOL_RECYCLE = 3600
```

---

## Backup & Recovery

### Database Backup

```bash
# Manual backup
pg_dump -U voice_user -h localhost voice_assistant > backup.sql

# Automated backups (AWS RDS)
aws rds create-db-snapshot \
  --db-instance-identifier voice-assistant-db \
  --db-snapshot-identifier voice-assistant-backup-$(date +%Y%m%d)
```

### Disaster Recovery

```bash
# Restore from snapshot
pg_restore -U voice_user -d voice_assistant backup.sql
```

---

## Performance Tuning

### Database Optimization

```sql
-- Create indexes
CREATE INDEX idx_conversations_user_id ON conversations(user_id);
CREATE INDEX idx_messages_conversation_id ON messages(conversation_id);

-- Analyze query performance
EXPLAIN ANALYZE SELECT * FROM conversations WHERE user_id = ?;
```

### Caching Strategy

```python
# Redis caching in backend
@cache.cached(timeout=300, key_prefix='conversation')
async def get_conversation(conversation_id):
    return await db.get_conversation(conversation_id)
```

---

## Security Checklist

- [ ] Environment variables properly configured
- [ ] Database user with limited permissions
- [ ] SSL/TLS enabled
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Input validation on all endpoints
- [ ] Regular security updates
- [ ] Secrets not stored in version control
- [ ] Firewall rules configured
- [ ] DDoS protection enabled

---

## Troubleshooting

### Backend won't start
```bash
docker-compose logs backend
# Check for port conflicts or missing dependencies
```

### Database connection errors
```bash
docker-compose exec postgres psql -U voice_user -d voice_assistant
# Test database connectivity
```

### High memory usage
```bash
docker stats
# Monitor and adjust resource limits
```

---

For more help, see:
- [AWS Documentation](https://aws.amazon.com)
- [Google Cloud Documentation](https://cloud.google.com/docs)
- [Kubernetes Documentation](https://kubernetes.io/docs)
