#!/usr/bin/env python3
import requests
import json

# Test the generator directly
response = requests.post("http://localhost:8000/api/generate/agent-builder", 
    json={"platform_name": "slack", "selected_capabilities": [
        {"name": "Send Message", "endpoint": "/api/chat.postMessage", "method": "POST"}
    ]})

if response.status_code == 200:
    data = response.json()
    print("Success:", data.get('success'))
    print("Generation method:", data.get('generation_method'))
    
    files = data.get('files', {})
    if files:
        for filename, code in files.items():
            print(f"\n=== {filename} ===")
            print("Length:", len(code))
            print("Has @classmethod:", '@classmethod' in code)
            print("Has node_type:", 'node_type=' in code)
            print("Has config_schema:", 'config_schema=' in code)
            print("First 500 chars:")
            print(code[:500])
            print("\n")
    else:
        print("No files generated")
        print("Full response:", json.dumps(data, indent=2))
else:
    print(f"Error: {response.status_code}")
    print(response.text)