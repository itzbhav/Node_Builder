#!/usr/bin/env python3
"""
Minimal version of main.py to test FastAPI app
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Any, Optional
import json
import os

app = FastAPI(title="Universal Integration Builder", version="2.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services one by one
print("🔍 Initializing services...")

try:
    from services.api_discovery import UltraEffectiveAPIDiscovery
    api_discovery = UltraEffectiveAPIDiscovery()
    print("✅ API Discovery initialized")
except Exception as e:
    print(f"❌ API Discovery failed: {str(e)}")
    api_discovery = None

try:
    from services.ai_suggestions import AISuggestionService
    ai_service = AISuggestionService()
    print("✅ AI Suggestions initialized")
except Exception as e:
    print(f"❌ AI Suggestions failed: {str(e)}")
    ai_service = None

try:
    from services.code_generator import EnhancedADKGenerator
    adk_generator = EnhancedADKGenerator()
    print("✅ Code Generator initialized")
except Exception as e:
    print(f"❌ Code Generator failed: {str(e)}")
    adk_generator = None

class PlatformRequest(BaseModel):
    platform_name: str

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": "2.0",
        "services": {
            "ai_suggestions": "active" if ai_service else "inactive",
            "api_discovery": "active" if api_discovery else "inactive", 
            "adk_generator": "active" if adk_generator else "inactive"
        }
    }

@app.get("/api/platforms/supported")
async def get_supported_platforms():
    """Get list of supported platforms"""
    return {
        "platforms": [
            "slack", "github", "gmail", "notion", "discord", "telegram",
            "trello", "asana", "jira", "salesforce", "hubspot", "zoho",
            "dropbox", "google_drive", "onedrive", "box", "calendly",
            "zoom", "teams", "whatsapp", "instagram", "twitter", "linkedin"
        ],
        "discovery_method": "ultra_effective",
        "agent_builder_compatible": True
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting Universal Integration Builder v2.0...")
    print("✅ Services initialized")
    uvicorn.run(app, host="0.0.0.0", port=8002) 