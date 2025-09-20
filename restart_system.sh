#!/bin/bash

echo "🔄 Complete System Restart with All Fixes"
echo "=========================================="

# Kill any existing processes
echo "1. Stopping existing servers..."
kill -9 $(lsof -t -i:8000) 2>/dev/null
kill -9 $(lsof -t -i:3000) 2>/dev/null
sleep 2

# Start backend
echo "2. Starting backend with fixes..."
cd "/home/bhava/QUANTA OPS/RA BUILD/backend"
# Load environment variables from .env file
source .env
python3 main.py > ../backend.log 2>&1 &
BACKEND_PID=$!
echo "   Backend started (PID: $BACKEND_PID)"
sleep 3

# Rebuild frontend
echo "3. Rebuilding frontend with fixes..."
cd "/home/bhava/QUANTA OPS/RA BUILD/frontend"

# Force rebuild
rm -rf node_modules/.cache 2>/dev/null
npm start > ../frontend.log 2>&1 &
FRONTEND_PID=$!
echo "   Frontend started (PID: $FRONTEND_PID)"

echo ""
echo "✅ System restarted with all fixes!"
echo ""
echo "⚠️  CRITICAL: Clear your browser data!"
echo "======================================"
echo "1. Open browser DevTools (F12)"
echo "2. Go to Application tab"
echo "3. Under Storage, click 'Clear site data'"
echo "4. Refresh the page (F5)"
echo ""
echo "OR in Console tab, run:"
echo "  localStorage.clear();"
echo "  sessionStorage.clear();"
echo "  location.reload();"
echo ""
echo "Then the system will show clean names!"
echo ""
echo "Press Ctrl+C to stop both servers"

wait