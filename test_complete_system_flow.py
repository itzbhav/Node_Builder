#!/usr/bin/env python3
"""
Test Complete System Flow with Claude-Powered Discovery
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

# Add backend/services to path
sys.path.insert(0, 'backend/services')

async def test_direct_integration():
    """Test the direct integration of Claude-powered discovery"""
    
    print("🚀 Testing Complete System Integration")
    print("=" * 70)
    
    try:
        # Test API Documentation Parser with Claude
        print("\n1️⃣ Testing API Documentation Parser with Claude...")
        from api_documentation_parser import APIDocumentationParser
        
        parser = APIDocumentationParser()
        result = await parser.parse_api_documentation(
            platform_name="Zoho Desk",
            doc_url=None  # Auto-discover
        )
        
        if result.get('success'):
            print(f"   ✅ Found {result.get('total_endpoints', 0)} endpoints")
            if '.in' in str(result.get('base_url', '')):
                print(f"   ✅ Using .in domain: {result['base_url']}")
        else:
            print(f"   ❌ Failed: {result.get('error')}")
        
        return result
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    result = asyncio.run(test_direct_integration())
    if result:
        print(f"\n✅ System integration test complete!")
    else:
        print(f"\n❌ System integration has issues")
