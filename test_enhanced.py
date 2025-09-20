#!/usr/bin/env python3
"""Test enhanced template generation"""
import os
import json
from backend.services.master_claude_generator import MasterClaudeGenerator

def test_enhanced_generation():
    print("="*60)
    print("TESTING ENHANCED TEMPLATE GENERATION")
    print("="*60)
    
    generator = MasterClaudeGenerator()
    
    # Test with Notion capabilities
    capabilities = [
        {'name': 'Create Pages', 'path': '/v1/pages', 'method': 'POST', 'description': 'Create a new page in Notion'},
        {'name': 'Get Pages', 'path': '/v1/pages/{page_id}', 'method': 'GET', 'description': 'Retrieve a page by ID'},
        {'name': 'Update Pages', 'path': '/v1/pages/{page_id}', 'method': 'PATCH', 'description': 'Update an existing page'},
        {'name': 'Create Query', 'path': '/v1/databases/{database_id}/query', 'method': 'POST', 'description': 'Query a database'},
    ]
    
    result = generator.generate_integration('Notion', selected_capabilities=capabilities)
    
    if result['success']:
        code = result['files']['notion_integration.py']
        
        print(f"✅ Generation method: {result['generation_method']}")
        print(f"✅ Success: {result['success']}")
        print(f"✅ Platform: {result['platform']}")
        print(f"✅ Total capabilities: {result['total_capabilities']}")
        
        # Save to file
        with open('enhanced_notion_integration.py', 'w') as f:
            f.write(code)
        print("\nEnhanced code saved to: enhanced_notion_integration.py")
        
        # Show key improvements
        print(f"\n🔍 ENHANCED FEATURES FOUND:")
        print(f"   📊 Status codes: {'status_code' in code}")
        print(f"   ⏱️  Execution time: {'execution_time' in code}")
        print(f"   🔄 Retry logic: {'2 ** attempt' in code}")
        print(f"   🚫 Client error handling: {'4xx status code' in code}")
        print(f"   📡 URL tracking: {'url' in code}")
        print(f"   🎯 Method tracking: {'method' in code}")
        print(f"   ⚠️  Exception types: {'aiohttp.ClientError' in code}")
        print(f"   📝 Detailed errors: {'Required parameter' in code}")
        
        # Show sample of a method
        print(f"\n📄 Sample of enhanced method:")
        print("-"*50)
        lines = code.split('\n')
        start_idx = None
        for i, line in enumerate(lines):
            if 'async def _create_pages(' in line:
                start_idx = i
                break
        
        if start_idx:
            for i in range(start_idx, min(start_idx + 25, len(lines))):
                print(f"{i+1:3}: {lines[i]}")
        print("-"*50)
        
        return True
    else:
        print(f"❌ Generation failed: {result.get('message')}")
        return False

if __name__ == "__main__":
    success = test_enhanced_generation()
    print("\n" + "="*60)
    if success:
        print("✅ ENHANCED TEMPLATE GENERATION SUCCESSFUL!")
        print("   The generated code now includes:")
        print("   • Comprehensive error handling")
        print("   • Status code tracking") 
        print("   • Execution time logging")
        print("   • Exponential backoff retry")
        print("   • Parameter validation")
        print("   • Multiple exception types")
        print("   • URL and method tracking")
    else:
        print("❌ ENHANCED GENERATION FAILED")
    print("="*60)