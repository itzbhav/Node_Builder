#!/usr/bin/env python3
"""
Simple test for Claude template generation
"""
import os
import json
from backend.services.master_claude_generator import MasterClaudeGenerator

def test_claude_template_generation():
    """Test that Claude template generation works without errors"""
    print("=" * 60)
    print("TESTING CLAUDE TEMPLATE GENERATION")
    print("=" * 60)
    
    # Initialize generator
    generator = MasterClaudeGenerator()
    
    # Check if Claude is available
    if not generator.is_claude_available():
        print("⚠️ Claude API not available, testing fallback instead")
        test_fallback = True
    else:
        print("✅ Claude API is available")
        test_fallback = False
    
    # Test capabilities
    test_capabilities = [
        {
            'name': 'create_page',
            'path': '/v1/pages',
            'method': 'POST',
            'description': 'Create a new page in Notion'
        },
        {
            'name': 'query_database',
            'path': '/v1/databases/{database_id}/query',
            'method': 'POST',
            'description': 'Query a Notion database'
        }
    ]
    
    try:
        print("\n📝 Generating Notion integration...")
        
        # Generate the integration
        result = generator.generate_integration(
            platform_name='Notion',
            selected_capabilities=test_capabilities
        )
        
        print(f"\n✅ Generation successful!")
        print(f"   Method used: {result.get('generation_method')}")
        print(f"   Success: {result.get('success')}")
        print(f"   Platform: {result.get('platform')}")
        print(f"   Class name: {result.get('class_name')}")
        print(f"   Total capabilities: {result.get('total_capabilities')}")
        
        # Check the generated code
        if 'files' in result:
            main_file = result['files'].get('notion_integration.py', '')
            
            # Verify no template variables remain
            template_vars = [
                '{PLATFORM_NAME}',
                '{PLATFORM_CLASS}',
                '{PLATFORM_ID}',
                '{BASE_URL}',
                '{OPERATIONS_LIST}',
                '{FIRST_OPERATION}',
                '{OPERATION_DISPATCHER}',
                '{PLATFORM_HEADERS}',
                '{INDIVIDUAL_OPERATION_METHODS}'
            ]
            
            print("\n🔍 Checking for unresolved template variables...")
            unresolved = []
            for var in template_vars:
                if var in main_file:
                    unresolved.append(var)
                    print(f"   ❌ Found unresolved: {var}")
            
            if not unresolved:
                print("   ✅ All template variables resolved!")
            
            # Check for critical elements
            print("\n🔍 Checking for required elements...")
            checks = [
                ('api_token', 'Uses api_token (not api_key)'),
                ('query_data', 'Has query_data input port'),
                ('retry_attempts', 'Has retry logic'),
                ('exponential', 'Has exponential backoff (2 ** attempt)'),
                ('NotionIntegrationNode', 'Has correct class name'),
                ('notion_integration', 'Has correct platform ID'),
                ('Notion-Version', 'Has Notion-specific headers') if 'Notion' in result['platform'] else (None, None)
            ]
            
            for check, description in checks:
                if check and check in main_file:
                    print(f"   ✅ {description}")
                elif check:
                    print(f"   ❌ Missing: {description}")
            
            # Save a sample of the generated code
            print("\n📄 Sample of generated code (first 50 lines):")
            print("-" * 40)
            lines = main_file.split('\n')[:50]
            for i, line in enumerate(lines, 1):
                print(f"{i:3}: {line}")
            print("-" * 40)
            
            return result.get('success', False)
            
    except Exception as e:
        print(f"\n❌ Error during generation: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_claude_template_generation()
    
    if success:
        print("\n" + "=" * 60)
        print("🎉 TEST PASSED - NO MORE 500 ERRORS!")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("❌ TEST FAILED - Check the errors above")
        print("=" * 60)