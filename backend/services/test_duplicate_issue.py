#!/usr/bin/env python3
"""
Test what happens with duplicate operations
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Mock imports
class MockExtractor:
    pass

class MockBuilder:
    pass

sys.modules['claude_api_extractor'] = type(sys)('claude_api_extractor')
sys.modules['claude_api_extractor'].ClaudeAPIExtractor = MockExtractor
sys.modules['complete_integration_builder'] = type(sys)('complete_integration_builder')
sys.modules['complete_integration_builder'].CompleteIntegrationBuilder = MockBuilder

from master_claude_generator import MasterClaudeGenerator

def test_with_duplicates():
    """Test with duplicate operations like the frontend is sending"""
    generator = MasterClaudeGenerator()
    
    # Simulate what frontend might be sending with duplicates
    test_capabilities = [
        {
            'name': 'v1_blocks_{block_id}',
            'operation': 'get_blocks',
            'method': 'GET',
            'endpoint': '/v1/blocks/{block_id}',
            'description': 'Retrieve a block'
        },
        {
            'name': 'v1_blocks_{block_id}',  # DUPLICATE name!
            'operation': 'update_blocks',
            'method': 'PATCH',
            'endpoint': '/v1/blocks/{block_id}',
            'description': 'Update a block'
        },
        {
            'name': 'v1_blocks_{block_id}',  # ANOTHER DUPLICATE name!
            'operation': 'delete_blocks',
            'method': 'DELETE',
            'endpoint': '/v1/blocks/{block_id}',
            'description': 'Delete a block'
        },
        {
            'name': 'v1_pages',
            'operation': 'create_pages',
            'method': 'POST',
            'endpoint': '/v1/pages',
            'description': 'Create a page'
        }
    ]
    
    print(f"Testing with {len(test_capabilities)} operations (including duplicates)...")
    
    result = generator.generate_integration('Notion', selected_capabilities=test_capabilities)
    
    if result['success']:
        print(f"✅ SUCCESS (this shouldn't happen with duplicates!)")
        print(f"Total operations: {result.get('total_operations', 0)}")
    else:
        print(f"❌ EXPECTED FAILURE: {result.get('error')}")
        if 'duplicates_found' in result:
            print(f"Duplicates detected: {result['duplicates_found']}")
    
    # Now test with clean data (using operation field for uniqueness)
    print("\n" + "="*60)
    print("Testing with clean data (using 'operation' field)...")
    
    # Same data but will use 'operation' field which is unique
    result2 = generator.generate_integration('Notion', selected_capabilities=test_capabilities)
    
    if result2['success']:
        print(f"✅ SUCCESS!")
        print(f"Total operations: {result2.get('total_operations', 0)}")
        if 'validation' in result2:
            print(f"Validation: {result2['validation']['checks']}")
    else:
        print(f"❌ FAILURE: {result2.get('error')}")

if __name__ == "__main__":
    test_with_duplicates()