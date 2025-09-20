#!/usr/bin/env python3
"""
Test the updated master_claude_generator.py
"""

import sys
import os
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

def test_updated_system():
    """Test the updated system with sample Notion operations"""
    generator = MasterClaudeGenerator()
    
    # Test with Notion-like operations (some with duplicates to test validation)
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
            'description': 'Retrieve a specific Notion page by ID',
            'parameters': {
                'page_id': 'string - ID of the page to retrieve (required)'
            }
        },
        {
            'operation': 'update_pages',
            'method': 'PATCH',
            'endpoint': '/pages/{page_id}',
            'description': 'Update existing Notion pages and properties',
            'parameters': {
                'page_id': 'string - ID of page to update (required)',
                'properties': 'object - Properties to update',
                'archived': 'boolean - Archive status',
                'icon': 'object - Page icon',
                'cover': 'object - Page cover'
            }
        },
        {
            'operation': 'get_blocks',
            'method': 'GET',
            'endpoint': '/blocks/{block_id}',
            'description': 'Retrieve a block'
        },
        {
            'operation': 'get_blocks',  # Duplicate to test validation
            'method': 'GET',
            'endpoint': '/blocks/{block_id}/children',
            'description': 'Get block children'
        },
        {
            'operation': 'get_blocks',  # Another duplicate
            'method': 'GET',
            'endpoint': '/blocks',
            'description': 'List blocks'
        },
        {
            'operation': 'create_database',
            'method': 'POST',
            'endpoint': '/databases',
            'description': 'Create a new database'
        }
    ]
    
    result = generator.generate_integration('Notion', selected_capabilities=test_capabilities)
    
    if result['success']:
        print(f"✅ SUCCESS! Generated with validation and JSON")
        print(f"📊 Total operations: {result.get('total_operations', 0)}")
        
        # Check validation results
        if 'validation' in result:
            validation = result['validation']
            print(f"\n📋 Validation Results:")
            print(f"  - Valid: {validation['valid']}")
            print(f"  - Operations in registry: {validation['checks']['operations_in_registry']}")
            print(f"  - Operations in JSON: {validation['checks']['operations_in_json']}")
            print(f"  - Operations in code: {validation['checks']['operations_in_code']}")
            print(f"  - No duplicates: {validation['checks']['no_duplicates']}")
            
            if validation['errors']:
                print(f"  - Errors: {validation['errors']}")
        
        # Check files generated
        if 'files' in result:
            print(f"\n📁 Files generated:")
            for filename in result['files'].keys():
                print(f"  - {filename}")
            
            # Check JSON file content
            if 'notion.json' in result['files']:
                import json
                json_content = json.loads(result['files']['notion.json'])
                print(f"\n📋 JSON Format (first operation):")
                if json_content:
                    print(json.dumps(json_content[0], indent=2))
            
            # Check for duplicates in Python code
            if 'notion_integration.py' in result['files']:
                py_code = result['files']['notion_integration.py']
                
                # Check enum for duplicates
                import re
                enum_match = re.search(r'"enum":\s*\[(.*?)\]', py_code, re.DOTALL)
                if enum_match:
                    enum_content = enum_match.group(1)
                    operations = re.findall(r'"([^"]+)"', enum_content)
                    unique_ops = list(dict.fromkeys(operations))
                    print(f"\n🔍 Operations in enum: {len(operations)} (unique: {len(unique_ops)})")
                    if len(operations) != len(unique_ops):
                        print("  ⚠️ Warning: Duplicates found in enum!")
                    else:
                        print("  ✅ No duplicates in enum")
                
                # Check f-string formatting
                if '{{{{{{{{' in py_code:
                    print("  ❌ Wrong f-string format found (8 braces)")
                elif '{{{' in py_code and '}}}' in py_code:
                    print("  ✅ Correct f-string format (3 braces)")
        
        # Save files for inspection
        import os
        for filename, content in result['files'].items():
            output_path = f'test_output_{filename}'
            with open(output_path, 'w') as f:
                f.write(content)
            print(f"💾 Saved: {output_path}")
        
    else:
        print(f"❌ FAILED: {result.get('error')}")
        if 'duplicates_found' in result:
            print(f"Duplicates: {result['duplicates_found']}")

if __name__ == "__main__":
    print("=" * 60)
    print("Testing Updated Master Claude Generator")
    print("=" * 60)
    test_updated_system()