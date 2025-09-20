#!/usr/bin/env python3
"""
Test SMART Integration Builder
============================
Test the new API Documentation Parser + Enhanced Generator
"""

import asyncio
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Mock imports for testing
class MockExtractor:
    pass

class MockBuilder:
    pass

sys.modules['claude_api_extractor'] = type(sys)('claude_api_extractor')
sys.modules['claude_api_extractor'].ClaudeAPIExtractor = MockExtractor
sys.modules['complete_integration_builder'] = type(sys)('complete_integration_builder')
sys.modules['complete_integration_builder'].CompleteIntegrationBuilder = MockBuilder

from master_claude_generator import MasterClaudeGenerator

async def test_smart_integration():
    """Test the SMART Integration Builder"""
    print("🚀 TESTING SMART INTEGRATION BUILDER")
    print("="*60)
    
    generator = MasterClaudeGenerator()
    
    # Test 1: Generate integration without providing capabilities (uses smart parser)
    print("📋 TEST 1: Auto-discovery with Smart Parser")
    print("-" * 40)
    
    result = await generator.generate_integration(
        platform_name="Notion",
        documentation_url="https://developers.notion.com/reference"
    )
    
    if result.get('success'):
        print("✅ SMART INTEGRATION GENERATION SUCCESS!")
        print(f"📊 Platform: {result.get('platform')}")
        print(f"🔢 Total Operations: {result.get('total_operations', 'N/A')}")
        print(f"🎯 Generation Method: {result.get('generation_method', 'N/A')}")
        
        # Check if smart parsing info is available
        if 'smart_parsing' in result:
            smart_info = result['smart_parsing']
            print(f"🧠 Smart Parsing Info:")
            print(f"   📖 Source: {smart_info.get('source')}")
            print(f"   🔗 Base URL: {smart_info.get('base_url')}")
            print(f"   🔐 Auth Type: {smart_info.get('authentication', {}).get('type')}")
            print(f"   📊 Endpoints Found: {smart_info.get('total_endpoints_discovered')}")
            print(f"   🎯 Expected Success Rate: {smart_info.get('success_rate_expected')}")
        
        # Check generated files
        files = result.get('files', {})
        print(f"\n📁 Generated Files ({len(files)}):")
        for filename in files.keys():
            print(f"   ✓ {filename}")
            
        # Show JSON content sample
        json_file = f"{result.get('platform', 'platform').lower()}.json"
        if json_file in files:
            import json
            try:
                json_content = json.loads(files[json_file])
                print(f"\n📋 JSON Documentation Sample:")
                if json_content and len(json_content) > 0:
                    first_op = json_content[0]
                    print(f"   📌 Operation: {first_op.get('name')}")
                    print(f"   📝 Description: {first_op.get('description')}")
                    print(f"   ⚙️ Parameters: {len(first_op.get('parameters', {}))}")
            except:
                print("   ⚠️ Could not parse JSON content")
        
        print(f"\n🎉 SUCCESS: {result.get('message', 'Integration generated successfully!')}")
        
    else:
        print("❌ SMART INTEGRATION GENERATION FAILED")
        print(f"Error: {result.get('error')}")
    
    print("\n" + "="*60)
    print("📊 SMART INTEGRATION BUILDER TEST COMPLETE")

async def test_api_parser_only():
    """Test just the API Documentation Parser"""
    print("\n🔍 TESTING API DOCUMENTATION PARSER ONLY")
    print("-" * 40)
    
    try:
        from api_documentation_parser import APIDocumentationParser
        parser = APIDocumentationParser()
        
        result = await parser.parse_api_documentation(
            platform_name="Notion",
            doc_url="https://developers.notion.com/reference"
        )
        
        if result.get('success'):
            print("✅ API PARSER SUCCESS!")
            print(f"📖 Source: {result.get('source')}")
            print(f"🔗 Base URL: {result.get('base_url')}")
            print(f"🔐 Auth: {result.get('authentication', {}).get('type')}")
            print(f"📊 Total Endpoints: {result.get('total_endpoints', 0)}")
            
            # Show first few endpoints
            endpoints = result.get('endpoints', [])
            print(f"\n📋 First 5 Endpoints:")
            for i, endpoint in enumerate(endpoints[:5]):
                print(f"   {i+1}. {endpoint.get('operation')}: {endpoint.get('method')} {endpoint.get('endpoint')}")
        else:
            print("❌ API PARSER FAILED")
            print(f"Error: {result.get('error')}")
            
    except Exception as e:
        print(f"❌ API Parser test error: {str(e)}")

if __name__ == "__main__":
    print("🧪 SMART INTEGRATION BUILDER TESTS")
    print("="*60)
    
    # Run tests
    asyncio.run(test_api_parser_only())
    asyncio.run(test_smart_integration())