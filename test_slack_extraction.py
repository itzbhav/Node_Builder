#!/usr/bin/env python3
"""Test what Slack capabilities are being extracted"""

import requests
import json

def test_slack_capabilities():
    print("Testing Slack capability extraction...")
    
    # Test the endpoint the frontend uses
    response = requests.post("http://localhost:8000/api/platforms/custom/capabilities", json={
        "platform_name": "Slack"
    })
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Found {data.get('total_capabilities', 0)} capabilities")
        
        capabilities = data.get('capabilities', [])
        
        # Show first 5 capabilities
        print("\nFirst 5 capabilities:")
        for i, cap in enumerate(capabilities[:5], 1):
            print(f"{i}. Name: {cap.get('name')}")
            print(f"   Method: {cap.get('method')}")
            print(f"   Endpoint: {cap.get('endpoint')}")
            print(f"   Description: {cap.get('description')}")
            print()
        
        # Check the format
        if capabilities:
            first = capabilities[0]
            if first.get('name', '').startswith('api_'):
                print("⚠️  Issue: Names have 'api_' prefix")
                print("This is coming from the backend capability processing")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text[:500])

if __name__ == "__main__":
    test_slack_capabilities()