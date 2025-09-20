#!/bin/bash

echo "🧹 Clearing browser cache and starting fresh..."

# Kill existing processes
echo "Stopping existing servers..."
kill -9 $(lsof -t -i:8000) 2>/dev/null
kill -9 $(lsof -t -i:3000) 2>/dev/null

sleep 2

echo "Starting backend..."
cd "/home/bhava/QUANTA OPS/RA BUILD/backend"
# Load environment variables from .env file
source .env
python3 main.py &
BACKEND_PID=$!

sleep 3

echo "Starting frontend..."
cd "/home/bhava/QUANTA OPS/RA BUILD/frontend"
npm start &
FRONTEND_PID=$!

echo ""
echo "✅ System started!"
echo "Backend PID: $BACKEND_PID"
echo "Frontend PID: $FRONTEND_PID"
echo ""
echo "⚠️  IMPORTANT: Clear your browser cache!"
echo "1. Open Chrome DevTools (F12)"
echo "2. Go to Application tab"
echo "3. Click 'Clear Storage' and then 'Clear site data'"
echo "4. OR: Use Ctrl+Shift+R for hard refresh"
echo ""
echo "Then navigate to http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for user to stop
wait