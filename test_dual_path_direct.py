#!/usr/bin/env python3
"""
Test the dual-path endpoint directly to see endpoint count
"""

import requests
import json
import os

# Load environment variables from .env file
from dotenv import load_dotenv
load_dotenv()

def test_dual_path_endpoint():
    """Test the dual path endpoint to see actual response"""
    print("🧪 Testing /api/process/dual-path endpoint...")
    
    # Try both possible ports
    ports = [8000, 8001]
    
    for port in ports:
        try:
            url = f"http://localhost:{port}/api/process/dual-path"
            payload = {"platform_name": "Zoho Books"}
            
            print(f"📡 Testing {url}...")
            
            response = requests.post(url, json=payload, timeout=60)
            
            if response.status_code == 200:
                data = response.json()
                print(f"\n✅ SUCCESS on port {port}")
                print(f"   Platform: {data.get('platform', 'unknown')}")
                print(f"   Success: {data.get('success', False)}")
                print(f"   Total capabilities: {data.get('total_capabilities', 0)}")
                print(f"   Extraction method: {data.get('extraction_method', 'unknown')}")
                
                if data.get('capabilities'):
                    print(f"\n📝 First 5 capabilities:")
                    for i, cap in enumerate(data['capabilities'][:5], 1):
                        print(f"   {i}. {cap.get('name', 'unknown')}: {cap.get('method', '')} {cap.get('endpoint', '')}")
                
                # Save response to file
                with open(f'dual_path_response_port_{port}.json', 'w') as f:
                    json.dump(data, f, indent=2)
                
                return data
            else:
                print(f"❌ Port {port} returned status {response.status_code}")
                
        except Exception as e:
            print(f"❌ Port {port} failed: {e}")
            continue
    
    print("❌ No backend server found on ports 8000 or 8001")
    return None

if __name__ == "__main__":
    result = test_dual_path_endpoint()
    
    if result and result.get('total_capabilities', 0) < 50:
        print(f"\n⚠️ WARNING: Only {result.get('total_capabilities', 0)} endpoints found!")
        print("The improved extraction is not being used by the dual-path endpoint.")
        print("The backend might not be loading the improved extractor correctly.")
    elif result:
        print(f"\n✅ SUCCESS: {result.get('total_capabilities', 0)} endpoints found!")