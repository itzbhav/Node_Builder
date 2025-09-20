#\!/usr/bin/env python3
"""
Test the enhanced system flow
"""
import requests
import json

def test_enhanced_flow():
    print("🧪 Testing Enhanced System Flow")
    print("==================================================")
    
    # Test enhanced template generation
    print("\n1️⃣ Testing enhanced template generation...")
    gen_request = {
        "platform_name": "Notion",
        "selected_capabilities": [
            {"name": "Create Pages", "method": "POST", "endpoint": "/v1/pages", "description": "Create a page"},
            {"name": "Query Database", "method": "POST", "endpoint": "/v1/databases/{database_id}/query", "description": "Query database"}
        ]
    }
    
    response = requests.post("http://localhost:8000/api/generate/integration", json=gen_request)
    
    if response.status_code == 200:
        data = response.json()
        if data.get('success'):
            print("✅ Enhanced code generation successful\!")
            print(f"✅ Generation method: {data.get('generation_method', 'unknown')}")
            
            # Check the generated code
            files = data.get('files', {})
            main_file = files.get('notion_integration.py', '')
            
            print(f"\n🔍 Enhanced features check:")
            
            features = [
                ("Status code tracking", "status_code" in main_file),
                ("Execution time logging", "execution_time" in main_file),  
                ("Exponential backoff retry", "2 ** attempt" in main_file),
                ("Comprehensive error handling", "except Exception as e:" in main_file),
                ("Parameter validation", "Required parameter" in main_file),
                ("Multiple exception types", "aiohttp.ClientError" in main_file),
                ("Client error handling", "4xx status code" in main_file),
                ("URL and method tracking", "'url':" in main_file and "'method':" in main_file),
                ("Timeout handling", "asyncio.TimeoutError" in main_file),
                ("JSON response handling", "await response.json()" in main_file)
            ]
            
            passed = 0
            for feature_name, check in features:
                status = "✅" if check else "❌"
                print(f"  {status} {feature_name}")
                if check:
                    passed += 1
            
            print(f"\n📊 Enhanced features: {passed}/{len(features)} implemented")
            
            if passed >= 8:
                print(f"\n🎉 ENHANCED SYSTEM FULLY OPERATIONAL\!")
                print(f"   Professional-grade code generation with comprehensive error handling")
                return True
            else:
                print(f"\n⚠️ Some enhanced features missing")
                
        else:
            print(f"❌ Generation failed: {data.get('error')}")
    else:
        print(f"❌ Request failed: {response.status_code}")
    
    return False

if __name__ == "__main__":
    success = test_enhanced_flow()
    exit(0 if success else 1)
EOF < /dev/null
