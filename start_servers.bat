@echo off
echo 🚀 Starting Universal Integration Builder...
echo.

echo 🔧 Starting Backend API (Port 8000)...
start "Backend API" cmd /k "cd backend && python main.py"

echo.
echo ⏳ Waiting 5 seconds for backend to start...
timeout /t 5 /nobreak > nul

echo.
echo 🎨 Starting Frontend (Port 3000)...
start "Frontend UI" cmd /k "cd frontend && npm start"

echo.
echo ⏳ Waiting 10 seconds for frontend to start...
timeout /t 10 /nobreak > nul

echo.
echo ✅ Both servers should now be running!
echo.
echo 🌐 Frontend: http://localhost:3000
echo 🔧 Backend: http://localhost:8000
echo.
echo 📚 API Documentation: http://localhost:8000/docs
echo.
echo Press any key to check server status...
pause > nul

python check_servers.py

echo.
echo 🎯 Setup complete! Open http://localhost:3000 in your browser
pause 