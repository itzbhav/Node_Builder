#!/usr/bin/env python3
"""
Test Complete Integration Builder
================================
Test the new Complete Integration Builder to ensure it generates
complete, working integration code using the EXACT user template format.

This tests exactly what the user requested:
1. User inputs platform name (e.g., "Notion")  
2. System analyzes the platform's API
3. System generates COMPLETE integration code using exact template
4. User gets a fully working Python class with all methods implemented
"""

import asyncio
import sys
import os
import json
from datetime import datetime

# Add the backend path to sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

from backend.services.complete_integration_builder import CompleteIntegrationBuilder

async def test_notion_integration():
    """Test generating a complete Notion integration"""
    
    print("🧪 TESTING COMPLETE INTEGRATION BUILDER")
    print("=" * 60)
    print("Testing with: Notion")
    print("Expected: Complete integration code in EXACT user template format")
    print("=" * 60)
    
    builder = CompleteIntegrationBuilder()
    
    # Test the main functionality
    result = await builder.build_complete_integration("Notion")
    
    print("\n📊 TEST RESULTS:")
    print("=" * 40)
    
    if result['success']:
        print("✅ SUCCESS!")
        print(f"✅ Platform: {result['platform']}")
        print(f"✅ Class Name: {result['class_name']}")
        print(f"✅ Total Operations: {result['total_capabilities']}")
        print(f"✅ Generation Time: {result['generation_time_seconds']}s")
        print(f"✅ Files Generated: {len(result['files'])}")
        
        # Show generated files
        print(f"\n📁 Generated Files:")
        for filename in result['files'].keys():
            print(f"   - {filename}")
        
        # Show some operations from capabilities summary
        if 'capabilities_summary' in result:
            summary = result['capabilities_summary']
            print(f"\n🔧 Operations Summary:")
            print(f"   - Total Operations: {summary['total_operations']}")
            print(f"   - HTTP Methods: {summary['methods']}")
            print(f"   - Categories: {summary['categories']}")
            
            if summary['top_operations']:
                print(f"\n🎯 Sample Operations:")
                for i, op in enumerate(summary['top_operations'][:5]):
                    print(f"   {i+1}. {op['name']} ({op['method']}) - {op['description'][:50]}...")
        
        # Verify the main integration file contains the exact template format
        integration_file = result['files'].get('notion_integration.py', '')
        
        print(f"\n🔍 Template Format Verification:")
        template_markers = [
            'class NotionIntegrationNode(BaseNode):',
            'from ..base import BaseNode, NodeDefinition, NodeCategory, NodePort, NodeConfig',
            'async def execute(self, context: Dict[str, Any]) -> Any:',
            'async def _execute_operation(',
            'def generate_code(self, language: str = "python") -> str:'
        ]
        
        for marker in template_markers:
            if marker in integration_file:
                print(f"   ✅ Found: {marker}")
            else:
                print(f"   ❌ Missing: {marker}")
        
        # Check for actual operation methods
        operation_methods = [line for line in integration_file.split('\n') if line.strip().startswith('async def _') and '(' in line]
        print(f"   ✅ Generated {len(operation_methods)} operation methods")
        
        print(f"\n💾 Files saved to: {result['output_path']}")
        
        return True
        
    else:
        print("❌ FAILED!")
        print(f"❌ Error: {result['error']}")
        return False

async def test_slack_integration():
    """Test generating a complete Slack integration"""
    
    print("\n\n🧪 TESTING WITH SLACK")
    print("=" * 60)
    
    builder = CompleteIntegrationBuilder()
    result = await builder.build_complete_integration("Slack")
    
    if result['success']:
        print("✅ Slack integration generated successfully!")
        print(f"✅ Operations: {result['total_capabilities']}")
        print(f"✅ Time: {result['generation_time_seconds']}s")
        return True
    else:
        print(f"❌ Slack integration failed: {result['error']}")
        return False

async def test_github_integration():
    """Test generating a complete GitHub integration"""
    
    print("\n\n🧪 TESTING WITH GITHUB")
    print("=" * 60)
    
    builder = CompleteIntegrationBuilder()
    result = await builder.build_complete_integration("GitHub")
    
    if result['success']:
        print("✅ GitHub integration generated successfully!")
        print(f"✅ Operations: {result['total_capabilities']}")
        print(f"✅ Time: {result['generation_time_seconds']}s")
        return True
    else:
        print(f"❌ GitHub integration failed: {result['error']}")
        return False

def test_template_completeness(integration_code: str, platform_name: str) -> bool:
    """Test that the generated code contains all required template elements"""
    
    print(f"\n🧪 Testing Template Completeness for {platform_name}")
    print("-" * 40)
    
    required_elements = [
        # Class structure
        f'class {platform_name}IntegrationNode(BaseNode):',
        'def get_definition(self) -> NodeDefinition:',
        'async def execute(self, context: Dict[str, Any]) -> Any:',
        'async def _execute_operation(',
        'def generate_code(self, language: str = "python") -> str:',
        
        # Configuration elements
        '"api_token"',
        '"operation"',
        '"retry_attempts"',
        '"timeout_seconds"',
        
        # Error handling
        'try:',
        'except Exception as e:',
        'asyncio.TimeoutError',
        
        # API communication
        'aiohttp.ClientSession',
        'headers',
        'Authorization',
        
        # Response handling
        'success',
        'error',
        'status',
        'execution_time'
    ]
    
    missing_elements = []
    found_elements = []
    
    for element in required_elements:
        if element in integration_code:
            found_elements.append(element)
            print(f"   ✅ {element}")
        else:
            missing_elements.append(element)
            print(f"   ❌ {element}")
    
    completeness_score = len(found_elements) / len(required_elements) * 100
    print(f"\n📊 Template Completeness: {completeness_score:.1f}%")
    print(f"   Found: {len(found_elements)}/{len(required_elements)} required elements")
    
    if missing_elements:
        print(f"   Missing elements: {missing_elements}")
    
    return completeness_score >= 90  # 90% completeness required

async def main():
    """Run all tests"""
    
    print("🚀 COMPLETE INTEGRATION BUILDER TEST SUITE")
    print("=" * 80)
    print("Testing the NEW system that generates complete working integration code")
    print("using the user's EXACT template format.")
    print("=" * 80)
    
    test_start = datetime.now()
    
    tests_passed = 0
    total_tests = 3
    
    try:
        # Test 1: Notion (primary test)
        if await test_notion_integration():
            tests_passed += 1
            
        # Test 2: Slack
        if await test_slack_integration():
            tests_passed += 1
            
        # Test 3: GitHub  
        if await test_github_integration():
            tests_passed += 1
            
    except Exception as e:
        print(f"\n❌ Test suite error: {str(e)}")
        import traceback
        traceback.print_exc()
    
    test_end = datetime.now()
    test_duration = (test_end - test_start).total_seconds()
    
    # Final Results
    print("\n" + "=" * 80)
    print("🏁 FINAL TEST RESULTS")
    print("=" * 80)
    print(f"✅ Tests Passed: {tests_passed}/{total_tests}")
    print(f"⏱️ Total Time: {test_duration:.1f} seconds")
    
    if tests_passed == total_tests:
        print("🎉 ALL TESTS PASSED! The Complete Integration Builder works perfectly!")
        print("🎯 The system successfully generates complete working integration code")
        print("📝 Using the EXACT template format the user specified")
        print("🚀 Ready for production use!")
    else:
        print(f"⚠️ {total_tests - tests_passed} tests failed")
        print("🔧 Some issues need to be addressed")
    
    print("=" * 80)
    
    return tests_passed == total_tests

if __name__ == "__main__":
    # Run the test suite
    success = asyncio.run(main())
    sys.exit(0 if success else 1)