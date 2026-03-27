@echo off
REM Frontline Desk Support - Windows Setup Script

echo.
echo 🚀 Frontline Desk Support - Setup Script
echo ========================================
echo.

REM Check prerequisites
echo ✓ Checking prerequisites...

where docker >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Docker is not installed. Please install Docker first.
    exit /b 1
)

where docker-compose >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Docker Compose is not installed. Please install Docker Compose first.
    exit /b 1
)

echo ✅ Docker and Docker Compose are installed
echo.

REM Setup environment
echo 📝 Setting up environment...

if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo ✅ .env file created
    echo.
    echo ⚠️  Please edit .env and add your API keys:
    echo    - OPENAI_API_KEY
    echo    - GOOGLE_CLOUD_KEY
    echo    - DEEPGRAM_API_KEY
    echo    - AZURE_SPEECH_KEY
) else (
    echo ✅ .env file already exists
)

echo.

REM Build and start services
echo 🐳 Building and starting Docker services...

docker-compose build --no-cache

echo Starting services...
docker-compose up -d

echo ✅ Services started
echo.

REM Wait for services
echo ⏳ Waiting for services to be ready...
timeout /t 10

REM Check status
echo Checking service status...
docker-compose ps

echo.
echo ✅ Setup complete!
echo.
echo 🎉 Access your application:
echo    Frontend:    http://localhost:3000
echo    API Docs:    http://localhost:5000/docs
echo    Admin Panel: http://localhost:3000/admin
echo    Grafana:     http://localhost:3001 (admin/admin)
echo.
echo 📖 Documentation:
echo    Quick Start:  .\QUICKSTART.md
echo    API Docs:     .\docs\API.md
echo    Deployment:   .\docs\DEPLOYMENT.md
echo.
echo 🔐 Remember to:
echo    1. Update .env with your API keys
echo    2. Change default passwords
echo    3. Configure CORS origins
echo    4. Enable HTTPS in production
echo.
