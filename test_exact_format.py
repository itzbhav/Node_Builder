#!/usr/bin/env python3
import requests
import json

# Test with Notion-like platform to match expected format
response = requests.post("http://localhost:8000/api/generate/agent-builder", 
    json={
        "platform_name": "notion", 
        "selected_capabilities": [
            {"name": "Query Database", "endpoint": "/v1/databases/query", "method": "POST"},
            {"name": "Create Page", "endpoint": "/v1/pages", "method": "POST"},
            {"name": "Search", "endpoint": "/v1/search", "method": "POST"}
        ]
    },
    timeout=60
)

if response.status_code == 200:
    data = response.json()
    print("Success:", data.get('success'))
    print("Generation method:", data.get('generation_method'))
    
    files = data.get('files', {})
    if files:
        code = files.get('notion_integration.py', '')
        print("\n=== Checking Format ===")
        print("Has 'def get_definition(self)':", 'def get_definition(self)' in code)
        print("NO @classmethod:", '@classmethod' not in code)
        print("Has NodeConfig:", 'NodeConfig' in code)
        print("Has config with schema:", 'config=NodeConfig' in code)
        print("Has id= parameter:", 'id="notion_integration"' in code)
        print("Has inputs with id=:", 'id="trigger"' in code)
        print("Has outputs with id=:", 'id="result"' in code)
        print("Has execute(self, context):", 'async def execute(self, context: Dict[str, Any])' in code)
        print("Has _execute_operation:", '_execute_operation' in code)
        
        print("\n=== First 1500 chars of code ===")
        print(code[:1500])
    else:
        print("No files generated")
else:
    print(f"Error: {response.status_code}")
    print(response.text)