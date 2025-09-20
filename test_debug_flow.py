#!/usr/bin/env python3
"""Debug the flow to see what's happening"""

import requests
import json

def test_debug():
    print("Debugging capability extraction flow...")
    
    # Make request with debug output
    response = requests.post("http://localhost:8000/api/platforms/custom/capabilities", json={
        "platform_name": "TestPlatform"  # Use a platform that won't be cached
    })
    
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"Discovery method: {data.get('discovery_method')}")
        print(f"Total capabilities: {data.get('total_capabilities')}")
        
        caps = data.get('capabilities', [])
        if caps:
            first = caps[0]
            print(f"\nFirst capability structure:")
            for key, value in first.items():
                print(f"  {key}: {value}")

if __name__ == "__main__":
    test_debug()