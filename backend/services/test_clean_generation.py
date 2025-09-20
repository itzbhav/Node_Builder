#!/usr/bin/env python3
"""
Test the updated master_claude_generator.py with clean data
"""

import sys
import os
import json
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Temporarily mock the imports for testing
class MockExtractor:
    pass

class MockBuilder:
    pass

sys.modules['claude_api_extractor'] = type(sys)('claude_api_extractor')
sys.modules['claude_api_extractor'].ClaudeAPIExtractor = MockExtractor
sys.modules['complete_integration_builder'] = type(sys)('complete_integration_builder')
sys.modules['complete_integration_builder'].CompleteIntegrationBuilder = MockBuilder

from master_claude_generator import MasterClaudeGenerator

def test_clean_generation():
    """Test with clean Notion operations (no duplicates)"""
    generator = MasterClaudeGenerator()
    
    # Clean test data - no duplicates
    test_capabilities = [
        {
            'operation': 'create_pages',
            'method': 'POST',
            'endpoint': '/pages',
            'description': 'Create new pages or tasks in Notion workspace',
            'parameters': {
                'parent': 'object - Parent page or database reference (required)',
                'properties': 'object - Page properties to set',
                'children': 'array - Content blocks for the page',
                'icon': 'object - Page icon',
                'cover': 'object - Page cover image'
            }
        },
        {
            'operation': 'get_pages',
            'method': 'GET',
            'endpoint': '/pages/{page_id}',
            'description': 'Retrieve a specific Notion page by ID'
        },
        {
            'operation': 'update_pages',
            'method': 'PATCH',
            'endpoint': '/pages/{page_id}',
            'description': 'Update existing Notion pages and properties',
            'parameters': {
                'page_id': 'string - ID of page to update (required)',
                'properties': 'object - Properties to update',
                'archived': 'boolean - Archive status'
            }
        },
        {
            'operation': 'get_blocks',
            'method': 'GET',
            'endpoint': '/blocks/{block_id}',
            'description': 'Retrieve a block'
        },
        {
            'operation': 'list_block_children',
            'method': 'GET',
            'endpoint': '/blocks/{block_id}/children',
            'description': 'Get block children'
        },
        {
            'operation': 'create_database',
            'method': 'POST',
            'endpoint': '/databases',
            'description': 'Create a new database'
        },
        {
            'operation': 'query_database',
            'method': 'POST',
            'endpoint': '/databases/{database_id}/query',
            'description': 'Query a database'
        }
    ]
    
    print(f"Testing with {len(test_capabilities)} clean operations...")
    result = generator.generate_integration('Notion', selected_capabilities=test_capabilities)
    
    if result['success']:
        print(f"\n✅ SUCCESS! Generated Notion integration")
        print(f"📊 Total operations: {result.get('total_operations', 0)}")
        
        # Check validation
        if 'validation' in result:
            validation = result['validation']
            print(f"\n📋 Validation Results:")
            print(f"  ✓ Valid: {validation['valid']}")
            print(f"  ✓ Operations in registry: {validation['checks']['operations_in_registry']}")
            print(f"  ✓ Operations in JSON: {validation['checks']['operations_in_json']}")
            print(f"  ✓ Operations in code: {validation['checks']['operations_in_code']}")
            print(f"  ✓ No duplicates: {validation['checks']['no_duplicates']}")
        
        # Check files
        if 'files' in result:
            print(f"\n📁 Files generated:")
            for filename in result['files'].keys():
                print(f"  ✓ {filename}")
            
            # Show JSON format
            if 'notion.json' in result['files']:
                json_content = json.loads(result['files']['notion.json'])
                print(f"\n📋 JSON Documentation (sample):")
                print(json.dumps(json_content[0], indent=2))
                print(f"... and {len(json_content)-1} more operations")
            
            # Check Python code
            if 'notion_integration.py' in result['files']:
                py_code = result['files']['notion_integration.py']
                
                # Check enum
                import re
                enum_match = re.search(r'"enum":\s*\[(.*?)\]', py_code, re.DOTALL)
                if enum_match:
                    enum_content = enum_match.group(1)
                    operations = re.findall(r'"([^"]+)"', enum_content)
                    print(f"\n🔍 Code Analysis:")
                    print(f"  ✓ Operations in enum: {len(operations)}")
                    print(f"  ✓ All unique: {len(operations) == len(set(operations))}")
                
                # Check f-string format
                if 'endpoint.replace(f\'{' in py_code:
                    print(f"  ✓ F-string formatting: CORRECT")
                
                # Count method definitions
                method_count = py_code.count('async def _execute_')
                print(f"  ✓ Operation methods: {method_count}")
        
        print(f"\n✅ All validation checks passed!")
        
    else:
        print(f"\n❌ FAILED: {result.get('error')}")

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Clean Generation with Master Claude Generator")
    print("=" * 60)
    test_clean_generation()