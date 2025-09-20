#!/usr/bin/env python3
"""Test the API response to check if capabilities are returned"""

import requests
import json

def test_api_response():
    """Test the /api/generate/integration endpoint"""
    
    print("🧪 Testing API Response for Capabilities")
    print("=" * 50)
    
    # Prepare request
    url = "http://localhost:8000/api/generate/integration"
    
    # Create sample capabilities
    capabilities = [
        {"name": f"operation_{i}", "endpoint": f"/api/endpoint_{i}", "method": "POST"}
        for i in range(1, 21)  # 20 operations
    ]
    
    payload = {
        "platform_name": "notion",
        "selected_capabilities": capabilities,
        "agent_builder_enabled": True
    }
    
    print(f"📤 Sending request with {len(capabilities)} capabilities...")
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        
        data = response.json()
        
        print("\n📥 Response Analysis:")
        print(f"  ✅ Success: {data.get('success', False)}")
        print(f"  📦 Platform: {data.get('platform', 'N/A')}")
        
        # Check if capabilities are in response
        if 'capabilities' in data:
            caps = data['capabilities']
            print(f"  ✅ Capabilities in response: {len(caps)} items")
            
            # Show first 3 capabilities
            print("\n  📋 First 3 capabilities:")
            for i, cap in enumerate(caps[:3], 1):
                print(f"    {i}. {cap.get('name', 'unnamed')}")
        else:
            print("  ❌ No 'capabilities' field in response")
        
        # Check total_capabilities
        if 'total_capabilities' in data:
            print(f"  📊 Total capabilities: {data['total_capabilities']}")
        else:
            print("  ❌ No 'total_capabilities' field in response")
        
        # Check adk_package
        if 'adk_package' in data:
            pkg = data['adk_package']
            print(f"\n  📦 ADK Package:")
            print(f"    - Success: {pkg.get('success', False)}")
            print(f"    - Total capabilities: {pkg.get('total_capabilities', 'N/A')}")
            
            # Check if capabilities are in adk_package
            if 'capabilities' in pkg:
                print(f"    - Capabilities in package: {len(pkg['capabilities'])} items")
            else:
                print("    - No capabilities field in package")
        
        # Save response for inspection
        with open('test_api_response.json', 'w') as f:
            json.dump(data, f, indent=2)
        print("\n💾 Full response saved to test_api_response.json")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Request failed: {e}")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    result = test_api_response()
    
    if result and 'capabilities' in result and len(result['capabilities']) >= 20:
        print("\n✅ Test PASSED - API returns all capabilities!")
    else:
        print("\n❌ Test FAILED - API does not return all capabilities")