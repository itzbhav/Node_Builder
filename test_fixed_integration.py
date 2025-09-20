#!/usr/bin/env python3
"""
Test the fixed integration with proper field mapping
"""

import asyncio
import aiohttp
import json
from datetime import datetime

async def test_fixed_api():
    """Test the API with the field mapping fixes"""
    print("🧪 Testing Fixed Integration with Proper Field Mapping")
    print("=" * 70)
    
    base_url = "http://localhost:8000"
    
    async with aiohttp.ClientSession() as session:
        try:
            # Test the capabilities endpoint
            url = f"{base_url}/api/platforms/custom/capabilities"
            payload = {
                "platform_name": "Zoho Desk"
            }
            
            print(f"📤 Testing: {url}")
            print(f"📋 Payload: {json.dumps(payload, indent=2)}")
            
            async with session.post(url, json=payload) as response:
                status = response.status
                result = await response.json()
                
                print(f"\n📥 Response Status: {status}")
                
                if status == 200 and result.get('success'):
                    caps = result.get('capabilities', [])
                    print(f"✅ SUCCESS! Found {len(caps)} capabilities")
                    
                    # Check if the issues are fixed
                    if caps:
                        sample = caps[0]
                        print(f"\n🔍 Sample capability:")
                        print(f"  • ID: {sample.get('id')}")
                        print(f"  • Name: {sample.get('name')}")
                        print(f"  • Method: {sample.get('method')}")
                        print(f"  • Endpoint: {sample.get('endpoint')}")
                        print(f"  • Category: {sample.get('category')}")
                        
                        # Check if issues are fixed
                        issues_fixed = []
                        issues_remaining = []
                        
                        if sample.get('endpoint') != '/api/endpoint':
                            issues_fixed.append("✅ Real endpoints (not /api/endpoint)")
                        else:
                            issues_remaining.append("❌ Still using /api/endpoint")
                        
                        if sample.get('method') != 'GET' or any(c.get('method') == 'POST' for c in caps[:5]):
                            issues_fixed.append("✅ Multiple HTTP methods")
                        else:
                            issues_remaining.append("❌ Only GET methods")
                        
                        if sample.get('category') != 'General':
                            issues_fixed.append("✅ Proper categorization")
                        else:
                            issues_remaining.append("❌ Everything in General category")
                        
                        print(f"\n📊 Issue Status:")
                        for fix in issues_fixed:
                            print(f"  {fix}")
                        for issue in issues_remaining:
                            print(f"  {issue}")
                        
                        # Show more samples
                        print(f"\n📝 First 5 capabilities:")
                        for i, cap in enumerate(caps[:5], 1):
                            print(f"  {i}. {cap['method']:6} {cap['endpoint']:30} | {cap['category']:15} | {cap['name']}")
                        
                        if len(issues_fixed) >= 2:
                            print(f"\n🎉 MAJOR IMPROVEMENT! Issues are being fixed!")
                        
                    return True
                else:
                    print(f"❌ API Error: {result.get('error', 'Unknown error')}")
                    return False
                    
        except aiohttp.ClientError:
            print("❌ Cannot connect to backend. Is the server running?")
            print("Start with: cd backend && python main.py")
            return False
        except Exception as e:
            print(f"❌ Error: {e}")
            return False

if __name__ == "__main__":
    success = asyncio.run(test_fixed_api())
    
    print(f"\n{'='*70}")
    if success:
        print("✅ Test completed - check results above!")
    else:
        print("❌ Test failed - backend might not be running")
    print("💡 Make sure backend server is running: cd backend && python main.py")