#!/usr/bin/env python3
"""
Test Improved JSON Generation with Elaborate Descriptions
"""

import asyncio
import json
import sys
sys.path.insert(0, '.')

async def test_improved_json():
    """Test the improved JSON generation with elaborate descriptions"""
    
    from services.master_claude_generator import MasterClaudeGenerator
    
    generator = MasterClaudeGenerator()
    
    # Test with a sample platform
    result = await generator.generate_integration(
        platform_name="TestPlatform",
        documentation_url=None,
        selected_capabilities=[
            {
                'operation': 'create_user',
                'method': 'POST',
                'endpoint': '/api/users',
                'description': 'Creates a new user account',
                'category': 'User Management'
            },
            {
                'operation': 'list_projects',
                'method': 'GET',
                'endpoint': '/api/projects',
                'description': 'Lists all projects',
                'category': 'Project Management'
            },
            {
                'operation': 'update_task',
                'method': 'PATCH',
                'endpoint': '/api/tasks/{task_id}',
                'description': 'Updates task details',
                'category': 'Task Management'
            }
        ]
    )
    
    if result.get('success'):
        # Get the JSON file content
        json_content = result.get('files', {}).get('testplatform.json')
        if json_content:
            json_data = json.loads(json_content)
            
            print("✅ Improved JSON Generation Test")
            print("=" * 70)
            
            for op in json_data[:2]:  # Show first 2 operations
                print(f"\n📌 Operation: {op['name']}")
                print(f"   Method: {op['method']}")
                print(f"   Endpoint: {op['endpoint']}")
                print(f"   Category: {op['category']}")
                print(f"\n   📝 ELABORATE DESCRIPTION:")
                print(f"   {op['description']}")
                
                if 'detailed_info' in op:
                    print(f"\n   🎯 PURPOSE: {op['detailed_info']['purpose']}")
                    print(f"   📋 USE CASES:")
                    for use_case in op['detailed_info']['use_cases']:
                        print(f"      - {use_case}")
                    print(f"   📦 RESPONSE FORMAT: {op['detailed_info']['response_format']}")
                    print(f"   🔐 AUTH: {op['detailed_info']['authentication']}")
                    print(f"   ⏱️ RATE LIMITS: {op['detailed_info']['rate_limits']}")
                
                print("-" * 70)
            
            # Save sample to file
            with open('improved_json_sample.json', 'w') as f:
                json.dump(json_data, f, indent=2)
            
            print(f"\n✅ Full JSON saved to improved_json_sample.json")
            print(f"Total operations with elaborate descriptions: {len(json_data)}")
            
            return True
    else:
        print(f"❌ Generation failed: {result.get('error')}")
        return False

if __name__ == "__main__":
    success = asyncio.run(test_improved_json())
    if success:
        print("\n✅ JSON format improvement successful!")
    else:
        print("\n❌ JSON format improvement failed")