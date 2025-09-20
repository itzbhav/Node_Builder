#!/usr/bin/env python3
"""
Test Fixed Integration Generation with Improved Operation Priority
"""

import asyncio
import json
import sys
sys.path.insert(0, '.')

async def test_fixed_integration():
    """Test the fixed integration generation"""
    
    from services.master_claude_generator import MasterClaudeGenerator
    
    generator = MasterClaudeGenerator()
    
    # Test with a sample platform that has mixed operations
    result = await generator.generate_integration(
        platform_name="TestPlatform",
        documentation_url=None,
        selected_capabilities=[
            {
                'operation': 'list_users',  # Should be chosen as safe default
                'method': 'GET',
                'endpoint': '/api/users',
                'description': 'List all users',
                'category': 'User Management'
            },
            {
                'operation': 'create_user',
                'method': 'POST',
                'endpoint': '/api/users',
                'description': 'Creates a new user account',
                'category': 'User Management'
            },
            {
                'operation': 'get_user_details',
                'method': 'GET',
                'endpoint': '/api/users/{user_id}',
                'description': 'Get specific user details',
                'category': 'User Management'
            },
            {
                'operation': 'delete_user',
                'method': 'DELETE',
                'endpoint': '/api/users/{user_id}',
                'description': 'Delete user account',
                'category': 'User Management'
            }
        ]
    )
    
    if result.get('success'):
        print("✅ Fixed Integration Generation Test")
        print("=" * 70)
        
        # Check Python code for proper operation priority handling
        py_code = result.get('files', {}).get('testplatform_integration.py', '')
        
        print("🔍 Checking Operation Priority Handling...")
        
        # Check for the improved priority order
        if "trigger_data['operation']" in py_code:
            print("   ✅ Intent router operation priority (trigger_data['operation'])")
        else:
            print("   ❌ Missing intent router operation priority")
            
        if "trigger_data['tool_name']" in py_code:
            print("   ✅ LLM router tool_name priority (trigger_data['tool_name'])")
        else:
            print("   ❌ Missing LLM router tool_name priority")
            
        if "trigger_data['parameters']['operation']" in py_code:
            print("   ✅ Nested parameters operation priority")
        else:
            print("   ❌ Missing nested parameters operation priority")
            
        if "self.config.get('operation')" in py_code:
            print("   ✅ Node configuration fallback")
        else:
            print("   ❌ Missing node configuration fallback")
            
        if "query_data.get('operation')" in py_code:
            print("   ✅ Legacy query_data fallback")
        else:
            print("   ❌ Missing legacy query_data fallback")
        
        print("\n🎯 Checking Safe Default Operation...")
        
        # Check JSON for safe default
        json_content = result.get('files', {}).get('testplatform.json')
        if json_content:
            json_data = json.loads(json_content)
            print(f"   Total operations: {len(json_data)}")
            
            # Should choose 'list_users' as safe default (list operations have priority 1)
            safe_operations = [op for op in json_data if op['method'] == 'GET' and 'list' in op['name']]
            if safe_operations:
                print(f"   ✅ Safe 'list' operation found: {safe_operations[0]['name']}")
            else:
                print("   ❌ No safe 'list' operation found")
        
        print("\n🔧 Checking Error Handling...")
        
        if "Validate operation is supported" in py_code:
            print("   ✅ Operation validation added")
        else:
            print("   ❌ Missing operation validation")
            
        if "supported_operations" in py_code:
            print("   ✅ Supported operations check added")
        else:
            print("   ❌ Missing supported operations check")
        
        print("\n📋 Generated Operations:")
        for op in json_data[:3]:  # Show first 3
            print(f"   - {op['name']} ({op['method']}) - {op['description'][:50]}...")
        
        return True
    else:
        print(f"❌ Generation failed: {result.get('error')}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_fixed_integration())
    if success:
        print("\n✅ Fixed integration generation working properly!")
    else:
        print("\n❌ Fixed integration generation has issues")