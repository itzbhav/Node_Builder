#!/usr/bin/env python3
"""
Test script to verify the updated JSON format generation
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from services.master_claude_generator import MasterClaudeGenerator
import json

def test_json_format():
    print("🧪 Testing updated JSON format generation...")
    
    generator = MasterClaudeGenerator()
    
    # Test with some sample operations
    test_operations = [
        {
            'name': 'list_users',
            'endpoint': '/api/users',
            'method': 'GET',
            'description': 'List all users'
        },
        {
            'name': 'get_users',
            'endpoint': '/api/users/{user_id}',
            'method': 'GET',
            'description': 'Get specific user'
        },
        {
            'name': 'create_customers',
            'endpoint': '/api/customers',
            'method': 'POST',
            'description': 'Create new customer'
        },
        {
            'name': 'query_databases',
            'endpoint': '/api/databases/{database_id}/query',
            'method': 'POST',
            'description': 'Query database records'
        }
    ]
    
    # Test _generate_simple_json method
    print("\n📝 Testing _generate_simple_json method...")
    json_result = generator._generate_simple_json(test_operations)
    
    print(f"✅ Generated {len(json_result)} JSON entries")
    
    # Print first entry to verify format
    if json_result:
        print("\n🔍 Sample JSON entry:")
        print(json.dumps(json_result[0], indent=2))
        
        # Verify required fields
        required_fields = ['name', 'description', 'action', 'expected_output', 'parameters']
        first_entry = json_result[0]
        
        print("\n✅ Field verification:")
        for field in required_fields:
            if field in first_entry:
                print(f"  ✓ {field}: Present")
            else:
                print(f"  ✗ {field}: Missing")
        
        # Verify enhanced descriptions
        desc = first_entry.get('description', '')
        if 'workspace' in desc and 'metadata' in desc:
            print("  ✓ Enhanced description format: Present")
        else:
            print("  ✗ Enhanced description format: Missing")
    
    print("\n🎯 JSON format test completed!")
    return json_result

if __name__ == "__main__":
    test_json_format()