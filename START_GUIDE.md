# 🚀 How to Run the Integration Builder System

## Quick Start (Automatic)

Simply run:
```bash
./run_system.sh
```

This will:
- Start the backend on http://localhost:8000
- Start the frontend on http://localhost:3000
- Open your browser automatically

---

## Manual Start (Step by Step)

### Step 1: Start the Backend

**Terminal 1:**
```bash
cd backend
# Load environment variables from .env file
source ../.env
python3 main.py
```

You should see:
```
✅ Claude generators initialized
🤖 Claude API enabled - will generate high-quality code
🚀 Starting Universal Integration Builder v3.0...
INFO: Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Start the Frontend

**Terminal 2:**
```bash
cd frontend
npm start
```

You should see:
```
Compiled successfully!
You can now view frontend in the browser.
  Local:            http://localhost:3000
```

### Step 3: Open Your Browser

Navigate to: **http://localhost:3000**

---

## 🎯 How to Use the System

### Option 1: Automatic Discovery
1. Enter a platform name (e.g., "Slack", "Notion", "Discord")
2. Click "Analyze Platform"
3. System will discover API documentation automatically
4. Select capabilities you want
5. Click "Generate Integration"

### Option 2: Manual URL
1. Provide documentation URL (e.g., https://api.slack.com/methods)
2. Click "Process Documentation"
3. System will extract API endpoints
4. Select capabilities
5. Click "Generate Integration"

---

## 📊 Check System Status

### Backend Health Check:
```bash
curl http://localhost:8000/api/health
```

### API Documentation:
Open http://localhost:8000/docs in your browser

### View Logs:
```bash
# Backend logs
tail -f backend.log

# Frontend logs
tail -f frontend.log
```

---

## 🛑 Stop the System

### If using run_system.sh:
Press `Ctrl+C`

### If started manually:
- Backend: Press `Ctrl+C` in Terminal 1
- Frontend: Press `Ctrl+C` in Terminal 2

---

## 🔧 Troubleshooting

### Backend won't start:
- Check if port 8000 is in use: `lsof -i:8000`
- Kill existing process: `kill -9 $(lsof -t -i:8000)`

### Frontend won't start:
- Check if port 3000 is in use: `lsof -i:3000`
- Kill existing process: `kill -9 $(lsof -t -i:3000)`
- Install dependencies: `cd frontend && npm install`

### API Key Issues:
- Make sure the ANTHROPIC_API_KEY is set
- Check if the key is valid and has credits

### No endpoints extracted:
- Check backend logs for errors
- Verify the platform name or URL is correct
- Try a known platform like "Slack" or "Notion"

---

## ✅ Test the System

Run the test script:
```bash
python3 test_full_integration.py
```

This will verify:
- Backend is running
- API extraction is working
- Code generation is working
- Real endpoints are being extracted

---

## 🎉 Success Indicators

You know the system is working when:
1. Backend shows: "✅ Claude generators initialized"
2. Frontend opens at http://localhost:3000
3. You can analyze platforms and see capabilities
4. Generated code contains real API endpoints (not placeholders)
5. Downloads include complete integration packages

---

## 📝 Example Platforms to Try

- **Slack** - Team communication
- **Notion** - Workspace and notes
- **Discord** - Community chat
- **GitHub** - Code repository
- **Stripe** - Payments
- **Twilio** - SMS/Voice
- **OpenAI** - AI/ML APIs

Each will extract real, working API endpoints!