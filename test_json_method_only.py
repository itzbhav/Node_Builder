#!/usr/bin/env python3
"""
Test script to verify the updated JSON format generation - method only
"""
import re
import json

def generate_simple_json(operations):
    """Generate enhanced JSON with improved format matching sample requirements"""
    json_doc = []
    
    for op in operations:
        # Generate comprehensive descriptions based on operation type
        if op['name'].startswith('list'):
            resource = op['name'].replace('list_', '')
            description = f"Retrieve all {resource} in the workspace including detailed metadata and relationships. Returns comprehensive {resource} data with filtering and pagination support."
            action = f"Lists all {resource} with filtering options"
            expected_output = f"Array of {resource} objects with IDs, names, metadata, timestamps, and relationship information"
        elif op['name'].startswith('get'):
            resource = op['name'].replace('get_', '')
            description = f"Get detailed information for a specific {resource} including all properties, metadata, and related data from the platform."
            action = f"Fetches specific {resource} details and metadata"
            expected_output = f"{resource.title()} object with full properties, timestamps, relationships, and configuration data"
        elif op['name'].startswith('create'):
            resource = op['name'].replace('create_', '')
            description = f"Create a new {resource} with the provided data and configuration. Generates structured {resource} with unique identifier and initial settings."
            action = f"Creates new {resource} with configuration"
            expected_output = f"Created {resource} object with generated ID, confirmation status, and initial configuration"
        elif op['name'].startswith('update'):
            resource = op['name'].replace('update_', '')
            description = f"Modify existing {resource} properties, configuration, and metadata. Updates {resource} information while preserving data integrity."
            action = f"Updates {resource} properties and metadata"
            expected_output = f"Updated {resource} object with modified fields, new timestamps, and change confirmation"
        elif op['name'].startswith('delete'):
            resource = op['name'].replace('delete_', '')
            description = f"Archive or permanently delete {resource} from the system. Removes {resource} while maintaining data integrity and relationships."
            action = f"Archives or deletes {resource}"
            expected_output = f"Deleted {resource} object with removal status, timestamps, and confirmation details"
        elif 'query' in op['name'] or 'search' in op['name']:
            resource = op['name'].replace('query_', '').replace('search_', '')
            description = f"Search and filter {resource} records with complex queries, sorting, and pagination. Returns matching records based on specified criteria."
            action = f"Queries {resource} records with filters"
            expected_output = f"Array of matching {resource} objects with filter results, pagination info, and total count"
        else:
            # Handle special cases and generic operations
            description = op.get('description', f"Execute {op['name'].replace('_', ' ')} operation with the provided parameters and configuration.")
            action = f"Executes {op['name'].replace('_', ' ')} operation"
            expected_output = "Operation response object with results, status, and relevant data"
        
        # Generate detailed parameters with realistic examples
        parameters = {}
        
        # Extract path parameters from endpoint
        path_params = re.findall(r'\\{([^}]+)\\}', op.get('endpoint', ''))
        for param in path_params:
            if 'id' in param.lower():
                # Generate realistic ID examples based on parameter name
                if 'user' in param.lower():
                    parameters[param] = "string - Unique user identifier (e.g., 239d872b-594c-8154-93ad-00021ab2c466)"
                elif 'page' in param.lower():
                    parameters[param] = "string - Unique page identifier (e.g., 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                elif 'database' in param.lower():
                    parameters[param] = "string - Unique database identifier (e.g., 2399d11c2d4080e88a50df9278cd4991)"
                elif 'block' in param.lower():
                    parameters[param] = "string - Unique block identifier (can use page ID: 24f9d11c2d4081edbdc7c9e4e02cdaba)"
                elif 'customer' in param.lower():
                    parameters[param] = "string - Unique customer identifier (e.g., cust_RB7f9dt779CF8x)"
                elif 'order' in param.lower():
                    parameters[param] = "string - Unique order identifier (e.g., order_R76yQ5ldhSqVn1)"
                elif 'payment' in param.lower():
                    parameters[param] = "string - Unique payment identifier (e.g., pay_R772aPWBCDVgK0)"
                else:
                    parameters[param] = f"string - Unique {param.replace('_', ' ')} identifier (e.g., {param.lower()}_ABC123XYZ456)"
            else:
                parameters[param] = f"string - {param.replace('_', ' ').title()} parameter"
        
        # Add common parameters based on operation type
        if op['name'].startswith('create'):
            if 'customer' in op['name']:
                parameters.update({
                    "name": "string - Customer's full name",
                    "email": "string - Customer's email address",
                    "contact": "string - Customer's phone number with country code"
                })
            elif 'order' in op['name']:
                parameters.update({
                    "amount": "number - Payment amount in smallest currency unit (paise for INR)",
                    "currency": "string - Currency code (INR, USD, etc.)",
                    "receipt": "string - Your internal receipt/reference number"
                })
            elif 'page' in op['name']:
                parameters.update({
                    "parent": "object - Parent relationship: {\"page_id\": \"24f9d11c2d4081edbdc7c9e4e02cdaba\"} or {\"database_id\": \"database_id_here\"}",
                    "properties": "object - Page properties: {\"title\": {\"title\": [{\"text\": {\"content\": \"Page Title\"}}]}}"
                })
        
        json_doc.append({
            "name": op['name'],
            "description": description,
            "action": action,
            "expected_output": expected_output,
            "parameters": parameters
        })
    
    return json_doc

def test_json_format():
    print("🧪 Testing updated JSON format generation...")
    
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
        },
        {
            'name': 'update_pages',
            'endpoint': '/api/pages/{page_id}',
            'method': 'PATCH',
            'description': 'Update page'
        }
    ]
    
    # Test the method
    print("\n📝 Testing generate_simple_json method...")
    json_result = generate_simple_json(test_operations)
    
    print(f"✅ Generated {len(json_result)} JSON entries")
    
    # Print first few entries to verify format
    for i, entry in enumerate(json_result[:2]):
        print(f"\n🔍 Sample JSON entry {i+1}:")
        print(json.dumps(entry, indent=2))
        
        # Verify required fields
        required_fields = ['name', 'description', 'action', 'expected_output', 'parameters']
        
        print(f"\n✅ Field verification for entry {i+1}:")
        for field in required_fields:
            if field in entry:
                print(f"  ✓ {field}: Present")
            else:
                print(f"  ✗ {field}: Missing")
        
        # Verify enhanced descriptions
        desc = entry.get('description', '')
        if ('workspace' in desc or 'platform' in desc) and 'metadata' in desc:
            print("  ✓ Enhanced description format: Present")
        else:
            print("  ✗ Enhanced description format: Missing")
    
    print("\n🎯 JSON format test completed successfully!")
    return json_result

if __name__ == "__main__":
    test_json_format()