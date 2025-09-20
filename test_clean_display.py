#!/usr/bin/env python3
"""Test that capabilities have clean display names"""

import requests
import json

def test_clean_display():
    print("Testing clean display names for Slack capabilities...")
    
    # Test the endpoint the frontend uses
    response = requests.post("http://localhost:8000/api/platforms/custom/capabilities", json={
        "platform_name": "Slack"
    })
    
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Found {data.get('total_capabilities', 0)} capabilities")
        
        capabilities = data.get('capabilities', [])
        
        # Show first 10 capabilities with their clean display names
        print("\nFirst 10 capabilities with clean display names:")
        for i, cap in enumerate(capabilities[:10], 1):
            print(f"{i}. Display Name: {cap.get('name')}")
            print(f"   Operation ID: {cap.get('id', cap.get('operation'))}")
            print(f"   Endpoint: {cap.get('endpoint')}")
            print(f"   Description: {cap.get('description')[:80] if cap.get('description') else 'No description'}")
            print()
        
        # Check for clean display names
        issues = []
        for cap in capabilities[:10]:
            name = cap.get('name', '')
            if '_' in name:
                issues.append(f"Has underscore: {name}")
            if name.startswith('capability_'):
                issues.append(f"Has prefix: {name}")
            if name.lower() == name:
                issues.append(f"Not title case: {name}")
        
        if issues:
            print("⚠️  Issues found:")
            for issue in issues[:5]:
                print(f"  - {issue}")
        else:
            print("✅ All display names are clean!")
            
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text[:500])

if __name__ == "__main__":
    test_clean_display()