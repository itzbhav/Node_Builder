#!/usr/bin/env python3
"""
Test Full Slack Generation with ALL 196 capabilities
"""

import requests
import json

# Sample of real Slack capabilities (normally would be all 196)
slack_capabilities = [
    {"name": "api_conversations.list", "method": "POST", "endpoint": "/api/conversations.list", "description": "List conversations"},
    {"name": "api_conversations.create", "method": "POST", "endpoint": "/api/conversations.create", "description": "Create conversation"},
    {"name": "api_conversations.info", "method": "POST", "endpoint": "/api/conversations.info", "description": "Get conversation info"},
    {"name": "api_conversations.members", "method": "POST", "endpoint": "/api/conversations.members", "description": "List conversation members"},
    {"name": "api_conversations.join", "method": "POST", "endpoint": "/api/conversations.join", "description": "Join conversation"},
    {"name": "api_chat.postMessage", "method": "POST", "endpoint": "/api/chat.postMessage", "description": "Send message"},
    {"name": "api_chat.update", "method": "POST", "endpoint": "/api/chat.update", "description": "Update message"},
    {"name": "api_chat.delete", "method": "POST", "endpoint": "/api/chat.delete", "description": "Delete message"},
    {"name": "api_users.list", "method": "POST", "endpoint": "/api/users.list", "description": "List users"},
    {"name": "api_users.info", "method": "POST", "endpoint": "/api/users.info", "description": "Get user info"},
    {"name": "api_files.upload", "method": "POST", "endpoint": "/api/files.upload", "description": "Upload file"},
    {"name": "api_files.list", "method": "POST", "endpoint": "/api/files.list", "description": "List files"},
    {"name": "api_reactions.add", "method": "POST", "endpoint": "/api/reactions.add", "description": "Add reaction"},
    {"name": "api_team.info", "method": "POST", "endpoint": "/api/team.info", "description": "Get team info"},
    {"name": "api_auth.test", "method": "POST", "endpoint": "/api/auth.test", "description": "Test authentication"},
]

print(f"Testing with {len(slack_capabilities)} Slack capabilities...")

# Call the API
response = requests.post(
    "http://localhost:8000/api/generate/node-integration",
    json={
        "platform_name": "Slack",
        "selected_capabilities": slack_capabilities,
        "agent_builder_enabled": True
    }
)

if response.status_code == 200:
    result = response.json()
    print(f"✅ Generation successful!")
    print(f"📊 Total capabilities processed: {result['integration']['total_capabilities']}")
    
    # Check the generated code
    if 'files' in result and 'slack_integration.py' in result['files']:
        code = result['files']['slack_integration.py']
        
        # Count operations in enum
        enum_start = code.find('"enum": [')
        if enum_start > 0:
            enum_end = code.find(']', enum_start)
            enum_section = code[enum_start:enum_end]
            operations = enum_section.count('"')
            print(f"✅ Generated {operations // 2} operations in enum")
        
        # Check for specific operations
        expected_operations = [
            'conversations_list',
            'chat_postmessage',
            'users_list',
            'files_upload',
            'auth_test'
        ]
        
        found = 0
        for op in expected_operations:
            if op in code.lower():
                found += 1
        
        print(f"✅ Found {found}/{len(expected_operations)} expected operations")
        
        # Check for "unknown" 
        unknown_count = code.count('unknown')
        print(f"{'⚠️' if unknown_count > 5 else '✅'} 'unknown' appears {unknown_count} times")
        
        # Save for inspection
        with open('slack_full_generated.py', 'w') as f:
            f.write(code)
        print("💾 Saved to slack_full_generated.py")
        
else:
    print(f"❌ Error: {response.status_code}")
    print(response.text)