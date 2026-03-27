#!/bin/bash

# Frontline Desk Support - Setup Script
# This script automates the setup process

set -e

echo "🚀 Frontline Desk Support - Setup Script"
echo "========================================"
echo ""

# Check prerequisites
echo "✓ Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✅ Docker and Docker Compose are installed"
echo ""

# Setup environment
echo "📝 Setting up environment..."

if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created"
    echo ""
    echo "⚠️  Please edit .env and add your API keys:"
    echo "   - OPENAI_API_KEY"
    echo "   - GOOGLE_CLOUD_KEY"
    echo "   - DEEPGRAM_API_KEY"
    echo "   - AZURE_SPEECH_KEY"
else
    echo "✅ .env file already exists"
fi

echo ""

# Build and start services
echo "🐳 Building and starting Docker services..."

docker-compose build --no-cache

echo "Starting services..."
docker-compose up -d

echo "✅ Services started"
echo ""

# Wait for services to be ready
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check if services are running
echo "Checking service status..."
docker-compose ps

echo ""
echo "✅ Setup complete!"
echo ""
echo "🎉 Access your application:"
echo "   Frontend:    http://localhost:3000"
echo "   API Docs:    http://localhost:5000/docs"
echo "   Admin Panel: http://localhost:3000/admin"
echo "   Grafana:     http://localhost:3001 (admin/admin)"
echo ""
echo "📖 Documentation:"
echo "   Quick Start:  ./QUICKSTART.md"
echo "   API Docs:     ./docs/API.md"
echo "   Deployment:   ./docs/DEPLOYMENT.md"
echo ""
echo "🔐 Remember to:"
echo "   1. Update .env with your API keys"
echo "   2. Change default passwords"
echo "   3. Configure CORS origins"
echo "   4. Enable HTTPS in production"
echo ""
