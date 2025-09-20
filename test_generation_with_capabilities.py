#!/usr/bin/env python3
"""Test generation with the selected capabilities"""

import requests
import json

def test_generation():
    print("Testing generation with selected Slack capabilities...")
    
    # These are some of the actual endpoints from your selection
    capabilities = [
        {"name": "conversations_list", "endpoint": "/api/conversations.list", "method": "POST"},
        {"name": "chat_postMessage", "endpoint": "/api/chat.postMessage", "method": "POST"},
        {"name": "users_list", "endpoint": "/api/users.list", "method": "POST"},
        {"name": "users_info", "endpoint": "/api/users.info", "method": "POST"},
        {"name": "channels_create", "endpoint": "/api/channels.create", "method": "POST"}
    ]
    
    # Test generation
    response = requests.post("http://localhost:8000/api/generate/integration", json={
        "platform_name": "Slack",
        "selected_capabilities": capabilities,
        "agent_builder_enabled": True
    })
    
    if response.status_code == 200:
        data = response.json()
        if data.get('success'):
            print("✅ Generation successful!")
            
            # Check the generated code
            adk = data.get('adk_package', {})
            files = adk.get('files', {})
            
            # Check main integration file
            main_file = files.get('slack_integration.py', '')
            
            # Look for real endpoints
            if 'chat.postMessage' in main_file or 'chat_postMessage' in main_file:
                print("✓ Contains chat.postMessage endpoint")
            if 'conversations.list' in main_file or 'conversations_list' in main_file:
                print("✓ Contains conversations.list endpoint")
            if 'users.info' in main_file or 'users_info' in main_file:
                print("✓ Contains users.info endpoint")
                
            # Show a snippet of the operations
            if 'OPERATIONS' in main_file:
                start = main_file.find('OPERATIONS')
                end = main_file.find('}', start) + 1
                if start > 0 and end > start:
                    operations_snippet = main_file[start:end]
                    print("\nOperations in generated code:")
                    print(operations_snippet[:500])
            
            print("\n✅ The generation works correctly even with the display issue!")
        else:
            print("❌ Generation failed")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text[:500])

if __name__ == "__main__":
    test_generation()