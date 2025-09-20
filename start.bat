@echo off
echo 🌉 Starting Universal Integration Builder...
echo.

echo 📦 Installing dependencies...
call npm run install:all

echo.
echo 🚀 Starting development servers...
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo.

call npm run dev 