#!/bin/bash

# Quick Start Script for AI-Powered KAM Platform
# This script will set up and start both backend and frontend

set -e  # Exit on error

echo "🚀 Starting AI-Powered KAM Platform..."
echo ""

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# Check prerequisites
echo "Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed. Please install Python 3.9+ first.${NC}"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo -e "${YELLOW}⚠️  Node.js is not installed. Frontend will not work.${NC}"
    echo "Install Node.js 18+ from: https://nodejs.org/"
    SKIP_FRONTEND=true
else
    SKIP_FRONTEND=false
fi

echo -e "${GREEN}✅ Prerequisites checked${NC}"
echo ""

# Backend setup
echo "📦 Setting up backend..."
cd "$(dirname "$0")/backend"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies if needed
if [ ! -f "venv/.installed" ]; then
    echo "Installing Python dependencies (this may take a few minutes)..."
    pip install -r requirements.txt
    touch venv/.installed
else
    echo "Dependencies already installed"
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    if [ -f ".env.example" ]; then
        cp .env.example .env
    else
        cat > .env << EOF
DATABASE_URL=sqlite+aiosqlite:///./kam_platform.db
CORS_ORIGINS=http://localhost:3000
SECRET_KEY=dev-secret-key-change-in-production
ENVIRONMENT=development
EOF
    fi
    echo -e "${GREEN}✅ Created .env file${NC}"
fi

# Seed database if it doesn't exist
if [ ! -f "kam_platform.db" ]; then
    echo "Seeding database with sample data..."
    python -m app.db.seed_data
    echo -e "${GREEN}✅ Database seeded${NC}"
else
    echo "Database already exists"
fi

echo -e "${GREEN}✅ Backend setup complete!${NC}"
echo ""

# Frontend setup
if [ "$SKIP_FRONTEND" = false ]; then
    echo "📦 Setting up frontend..."
    cd ../frontend
    
    if [ ! -d "node_modules" ]; then
        echo "Installing Node dependencies (this may take a few minutes)..."
        npm install
    else
        echo "Dependencies already installed"
    fi
    
    echo -e "${GREEN}✅ Frontend setup complete!${NC}"
    echo ""
fi

cd ..

# Start instructions
echo "================================================"
echo -e "${GREEN}✨ Setup Complete!${NC}"
echo "================================================"
echo ""
echo "To start the platform, run these commands in separate terminals:"
echo ""
echo -e "${YELLOW}Terminal 1 - Backend:${NC}"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  uvicorn app.main:app --reload --port 8000"
echo ""
echo "  Then open: http://localhost:8000/docs"
echo ""

if [ "$SKIP_FRONTEND" = false ]; then
    echo -e "${YELLOW}Terminal 2 - Frontend:${NC}"
    echo "  cd frontend"
    echo "  npm run dev"
    echo ""
    echo "  Then open: http://localhost:3000"
    echo ""
fi

echo "Or use the start-backend.sh and start-frontend.sh scripts!"
echo ""

