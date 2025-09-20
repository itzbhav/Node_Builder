#!/bin/bash

echo "🔒 Starting Integration Builder System (Secure Version)"
echo "======================================================"

# Check if .env file exists
if [ ! -f ".env" ]; then
    echo "❌ Error: .env file not found!"
    echo "Please create a .env file with your API credentials:"
    echo "  ANTHROPIC_API_KEY=your_anthropic_api_key_here"
    echo "  OPENAI_API_KEY=your_openai_api_key_here"
    exit 1
fi

# Load environment variables from .env file
source .env

# Verify API key is set
if [ -z "$ANTHROPIC_API_KEY" ]; then
    echo "❌ Error: ANTHROPIC_API_KEY not set in .env file"
    exit 1
fi

echo "✅ Environment variables loaded from .env file"

# Function to kill process on port
kill_port() {
    port=$1
    pid=$(lsof -t -i:$port 2>/dev/null)
    if [ ! -z "$pid" ]; then
        echo "⚠️  Killing process on port $port (PID: $pid)"
        kill -9 $pid 2>/dev/null
        sleep 1
    fi
}

# Clean up any existing processes
echo "🧹 Cleaning up existing processes..."
kill_port 8000
kill_port 3000

# Start backend
echo ""
echo "📦 Starting Backend Server..."
cd backend
python3 main.py > ../backend.log 2>&1 &
BACKEND_PID=$!
echo "✅ Backend started (PID: $BACKEND_PID)"
echo "   URL: http://localhost:8000"
echo "   Logs: backend.log"

# Wait for backend to be ready
echo "⏳ Waiting for backend to be ready..."
sleep 3

# Check if backend is running
if curl -s http://localhost:8000/api/health > /dev/null; then
    echo "✅ Backend is healthy!"
else
    echo "❌ Backend failed to start. Check backend.log for errors"
    exit 1
fi

# Start frontend
echo ""
echo "🎨 Starting Frontend..."
cd ../frontend
npm start > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo "✅ Frontend starting (PID: $FRONTEND_PID)"
echo "   URL: http://localhost:3000"
echo "   Logs: frontend.log"

echo ""
echo "======================================"
echo "✅ System is starting up!"
echo ""
echo "📋 Access Points:"
echo "   Frontend: http://localhost:3000"
echo "   Backend API: http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "📝 Logs:"
echo "   Backend: tail -f backend.log"
echo "   Frontend: tail -f frontend.log"
echo ""
echo "🛑 To stop the system:"
echo "   Press Ctrl+C or run: kill $BACKEND_PID $FRONTEND_PID"
echo ""

# Trap Ctrl+C to cleanup
trap "echo ''; echo '🛑 Stopping system...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT

# Show combined logs
tail -f backend.log frontend.log