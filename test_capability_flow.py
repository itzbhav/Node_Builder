#!/usr/bin/env python3
"""
Test Capability Flow - Debug why 196 Slack capabilities become "unknown"
"""

import requests
import json

# Test data matching what frontend sends
test_capabilities = [
    {
        "name": "api_conversations.list",
        "description": "Slack API: conversations.list",
        "method": "POST",
        "endpoint": "/api/conversations.list"
    },
    {
        "name": "api_chat.postMessage", 
        "description": "Slack API: chat.postMessage",
        "method": "POST",
        "endpoint": "/api/chat.postMessage"
    },
    {
        "name": "api_users.list",
        "description": "Slack API: users.list",
        "method": "POST",
        "endpoint": "/api/users.list"
    }
]

# Test the endpoint
response = requests.post(
    "http://localhost:8000/api/generate/node-integration",
    json={
        "platform_name": "Slack",
        "selected_capabilities": test_capabilities,
        "agent_builder_enabled": True
    }
)

print("Response Status:", response.status_code)
if response.status_code == 200:
    result = response.json()
    
    # Check the generated code
    if 'files' in result and 'slack_integration.py' in result['files']:
        code = result['files']['slack_integration.py']
        
        # Look for operations enum
        if '"enum":' in code:
            # Find enum section
            lines = code.split('\n')
            for i, line in enumerate(lines):
                if '"enum":' in line:
                    print("\n✅ Found operations enum:")
                    # Print next few lines
                    for j in range(i, min(i+10, len(lines))):
                        print(lines[j])
                    break
        
        # Check for "unknown" operations
        unknown_count = code.count('unknown')
        print(f"\n📊 'unknown' appears {unknown_count} times in generated code")
        
        # Check if real endpoints are present
        real_endpoints = [
            'conversations_list',
            'chat_postmessage', 
            'users_list'
        ]
        
        for endpoint in real_endpoints:
            if endpoint in code.lower():
                print(f"✅ Found real endpoint: {endpoint}")
            else:
                print(f"❌ Missing endpoint: {endpoint}")
else:
    print("Error:", response.text)