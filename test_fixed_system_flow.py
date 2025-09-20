#!/usr/bin/env python3
"""Test the complete system flow with the improvements"""

import requests
import json
import time

def test_complete_flow():
    print("Testing Complete System Flow")
    print("=" * 50)
    
    # Test 1: Extract capabilities for Slack
    print("\n1. Extracting Slack capabilities...")
    response = requests.post("http://localhost:8000/api/platforms/custom/capabilities", json={
        "platform_name": "Slack"
    })
    
    if response.status_code == 200:
        data = response.json()
        print(f"Found {data.get('total_capabilities', 0)} capabilities")
        
        capabilities = data.get('capabilities', [])
        
        # Check if capabilities have clean names
        print("\nSample capabilities:")
        for i, cap in enumerate(capabilities[:5], 1):
            print(f"  {i}. {cap.get('name', 'Unknown')}")
            print(f"     - ID: {cap.get('id', cap.get('operation'))}")
            print(f"     - Endpoint: {cap.get('endpoint')}")
            print(f"     - Method: {cap.get('method')}")
        
        # Select some capabilities for generation
        selected = capabilities[:5] if capabilities else []
        
        # Test 2: Generate integration code
        print("\n2. Generating integration code...")
        gen_response = requests.post("http://localhost:8000/api/generate/integration", json={
            "platform_name": "Slack",
            "selected_capabilities": selected,
            "agent_builder_enabled": True
        })
        
        if gen_response.status_code == 200:
            gen_data = gen_response.json()
            if gen_data.get('success'):
                print("Code generation successful!")
                
                # Check the generated code
                adk = gen_data.get('adk_package', {})
                files = adk.get('files', {})
                
                main_file = files.get('slack_integration.py', '')
                
                # Check for BaseNode format
                checks = {
                    '@classmethod': '@classmethod decorator',
                    'get_definition': 'get_definition method',
                    'NodeDefinition': 'NodeDefinition class',
                    'async def execute': 'async execute method',
                    'node_type=': 'node_type parameter',
                    'config_schema=': 'config_schema parameter',
                    'OPERATIONS': 'OPERATIONS mapping'
                }
                
                print("\nCode format checks:")
                for check, desc in checks.items():
                    if check in main_file:
                        print(f"  PASS: Has {desc}")
                    else:
                        print(f"  FAIL: Missing {desc}")
                
                # Show a snippet of the operations
                if 'OPERATIONS' in main_file:
                    start = main_file.find('OPERATIONS')
                    end = main_file.find('}', start) + 1
                    if start > 0 and end > start:
                        snippet = main_file[start:min(start+300, end)]
                        print(f"\nOperations snippet:\n{snippet}")
                
                print("\nComplete system flow works!")
                return True
            else:
                print(f"Generation failed: {gen_data.get('error')}")
        else:
            print(f"Generation error: {gen_response.status_code}")
            print(gen_response.text[:500])
    else:
        print(f"Capability extraction error: {response.status_code}")
        print(response.text[:500])
    
    return False

if __name__ == "__main__":
    success = test_complete_flow()
    exit(0 if success else 1)