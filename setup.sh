#!/bin/bash

# Setup script for AI-Powered KAM Platform

echo "🚀 Setting up AI-Powered KAM Platform..."
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.9+ first."
    exit 1
fi

# Check Node
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

echo "✅ Python and Node.js found"
echo ""

# Backend setup
echo "📦 Setting up backend..."
cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing Python dependencies..."
pip install -r requirements.txt

echo "Creating .env file if it doesn't exist..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✅ Created .env file"
fi

echo "Seeding database with sample data..."
python -m app.db.seed_data

echo "✅ Backend setup complete!"
echo ""
deactivate

# Frontend setup
cd ../frontend
echo "📦 Setting up frontend..."
echo "Installing Node dependencies..."
npm install

echo "✅ Frontend setup complete!"
echo ""
cd ..

echo "✨ Setup complete!"
echo ""
echo "To start the platform:"
echo ""
echo "Backend (Terminal 1):"
echo "  cd backend"
echo "  source venv/bin/activate"
echo "  uvicorn app.main:app --reload --port 8000"
echo ""
echo "Frontend (Terminal 2):"
echo "  cd frontend"
echo "  npm run dev"
echo ""
echo "Then open http://localhost:3000 in your browser"
echo ""

