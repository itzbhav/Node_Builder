#!/usr/bin/env python3
"""
Test Improved Master Claude Generator with Zoho Desk
====================================================
This test verifies all the improvements:
1. No duplicate operations
2. Correct URL formatting
3. Proper parameter substitution
4. CRUD completeness check
5. Regional URL support
"""

import asyncio
import json
import sys
import os
from datetime import datetime

# Add backend services to path
sys.path.insert(0, 'backend/services')

from master_claude_generator_improved import ImprovedMasterClaudeGenerator


async def test_zoho_desk_generation():
    """Test Zoho Desk integration generation with improvements"""
    print("=" * 70)
    print("🧪 TESTING IMPROVED ZOHO DESK INTEGRATION GENERATION")
    print("=" * 70)
    print(f"Started at: {datetime.now().isoformat()}")
    print()
    
    # Initialize improved generator
    generator = ImprovedMasterClaudeGenerator()
    
    # Test with Zoho Desk
    platform_name = "Zoho Desk"
    documentation_url = "https://desk.zoho.com/DeskAPIDocument"
    
    print(f"📌 Platform: {platform_name}")
    print(f"📚 Documentation: {documentation_url}")
    print()
    
    # Generate integration
    print("🚀 Starting generation with improved system...")
    result = await generator.generate_integration(
        platform_name=platform_name,
        documentation_url=documentation_url,
        selected_capabilities=None  # Auto-discovery mode
    )
    
    print("\n" + "=" * 70)
    print("📊 GENERATION RESULTS")
    print("=" * 70)
    
    if result.get('success'):
        print("✅ Generation SUCCESSFUL!")
        print()
        
        # Display statistics
        print("📈 Statistics:")
        print(f"  • Total Operations: {result.get('total_operations', 0)}")
        print(f"  • Files Generated: {len(result.get('files', {}))}")
        print(f"  • Output Path: {result.get('output_path', 'N/A')}")
        print()
        
        # Display CRUD analysis
        if 'crud_analysis' in result:
            crud = result['crud_analysis']
            print("🔍 CRUD Analysis:")
            print(f"  • Total Resources: {crud.get('total_resources', 0)}")
            print(f"  • Complete CRUD: {crud.get('complete_resources', 0)}")
            print(f"  • Partial CRUD: {crud.get('partial_resources', 0)}")
            print(f"  • Summary: {crud.get('summary', 'N/A')}")
            print()
            
            # Show first 5 resources
            if 'resources' in crud:
                print("  📦 Sample Resources:")
                for i, (resource, ops) in enumerate(list(crud['resources'].items())[:5]):
                    crud_status = []
                    if ops.get('create'): crud_status.append('C')
                    if ops.get('read'): crud_status.append('R')
                    if ops.get('update'): crud_status.append('U')
                    if ops.get('delete'): crud_status.append('D')
                    if ops.get('list'): crud_status.append('L')
                    print(f"    {i+1}. {resource}: [{'/'.join(crud_status)}]")
            print()
        
        # Display validation results
        if 'validation' in result:
            val = result['validation']
            print("✔️ Validation Results:")
            print(f"  • Valid: {val.get('valid', False)}")
            if 'stats' in val:
                stats = val['stats']
                print(f"  • Total Operations: {stats.get('total_operations', 0)}")
                print(f"  • Unique Operations: {stats.get('unique_operations', 0)}")
                print(f"  • Code Lines: {stats.get('code_lines', 0)}")
            if 'issues' in val and val['issues']:
                print(f"  ⚠️ Issues Found:")
                for issue in val['issues']:
                    print(f"    - {issue}")
            print()
        
        # Check generated files for common issues
        if 'files' in result:
            print("🔎 Checking Generated Code Quality:")
            
            # Find the Python file
            py_file = None
            json_file = None
            for filename, content in result['files'].items():
                if filename.endswith('_integration.py'):
                    py_file = content
                elif filename.endswith('.json'):
                    json_file = content
            
            if py_file:
                # Check for duplicate operations
                import re
                operation_matches = re.findall(r"elif operation == '(\w+)'", py_file)
                operation_matches += re.findall(r"if operation == '(\w+)'", py_file)
                
                duplicates = []
                seen = set()
                for op in operation_matches:
                    if op in seen:
                        duplicates.append(op)
                    seen.add(op)
                
                if duplicates:
                    print(f"  ❌ Duplicate operations found: {duplicates}")
                else:
                    print(f"  ✅ No duplicate operations (checked {len(seen)} operations)")
                
                # Check for f-string issues
                if '{{base_url}}{{endpoint}}' in py_file:
                    print("  ❌ Incorrect f-string formatting found")
                elif '{base_url}{endpoint}' in py_file:
                    print("  ✅ Correct URL construction")
                
                # Check for parameter substitution
                if '{{{{' in py_file or '}}}}' in py_file:
                    print("  ❌ Incorrect parameter substitution found")
                else:
                    print("  ✅ Correct parameter substitution")
                
                # Check for regional URL support
                if '_get_base_url' in py_file and 'region' in py_file.lower():
                    print("  ✅ Regional URL support implemented")
                else:
                    print("  ⚠️ No regional URL support found")
                
                # Check for auth headers
                if 'Zoho-oauthtoken' in py_file:
                    print("  ✅ Correct Zoho authentication format")
                elif 'Bearer' in py_file:
                    print("  ⚠️ Using generic Bearer token (may need Zoho-specific)")
                
                # Check for CRUD operations
                crud_methods = {
                    'create': 'POST' in py_file,
                    'read': 'GET' in py_file,
                    'update': 'PUT' in py_file or 'PATCH' in py_file,
                    'delete': 'DELETE' in py_file
                }
                crud_found = [k for k, v in crud_methods.items() if v]
                print(f"  ✅ HTTP methods found: {', '.join(crud_found)}")
            
            if json_file:
                try:
                    operations = json.loads(json_file)
                    print(f"\n  📋 JSON Documentation:")
                    print(f"    • Total operations: {len(operations)}")
                    
                    # Group by method
                    method_counts = {}
                    for op in operations:
                        method = op.get('method', 'UNKNOWN')
                        method_counts[method] = method_counts.get(method, 0) + 1
                    
                    print(f"    • Method distribution:")
                    for method, count in sorted(method_counts.items()):
                        print(f"      - {method}: {count}")
                    
                    # Show first 5 operations
                    print(f"\n    • Sample operations:")
                    for i, op in enumerate(operations[:5]):
                        print(f"      {i+1}. {op.get('name', 'unknown')}: {op.get('method', '')} {op.get('endpoint', '')}")
                    
                except json.JSONDecodeError:
                    print("  ⚠️ Could not parse JSON documentation")
        
        print("\n" + "=" * 70)
        print("✅ TEST COMPLETED SUCCESSFULLY")
        print("=" * 70)
        
        # Save test results
        test_report = {
            'platform': platform_name,
            'timestamp': datetime.now().isoformat(),
            'success': True,
            'total_operations': result.get('total_operations', 0),
            'crud_analysis': result.get('crud_analysis', {}),
            'validation': result.get('validation', {}),
            'files_generated': list(result.get('files', {}).keys())
        }
        
        with open('zoho_desk_test_report.json', 'w') as f:
            json.dump(test_report, f, indent=2)
        print(f"\n💾 Test report saved to: zoho_desk_test_report.json")
        
    else:
        print("❌ Generation FAILED!")
        print(f"Error: {result.get('error', 'Unknown error')}")
        
        if 'duplicates_found' in result:
            print(f"\n⚠️ Duplicates found:")
            for dup in result['duplicates_found']:
                print(f"  - {dup}")
    
    print(f"\nCompleted at: {datetime.now().isoformat()}")
    return result


async def check_specific_endpoints():
    """Check if specific Zoho Desk endpoints are discovered"""
    print("\n" + "=" * 70)
    print("🔍 CHECKING SPECIFIC ZOHO DESK ENDPOINTS")
    print("=" * 70)
    
    # Expected Zoho Desk endpoints (sample)
    expected_endpoints = [
        ('GET', '/tickets'),
        ('POST', '/tickets'),
        ('GET', '/tickets/{ticket_id}'),
        ('PUT', '/tickets/{ticket_id}'),
        ('DELETE', '/tickets/{ticket_id}'),
        ('GET', '/contacts'),
        ('POST', '/contacts'),
        ('GET', '/contacts/{contact_id}'),
        ('PUT', '/contacts/{contact_id}'),
        ('DELETE', '/contacts/{contact_id}'),
        ('GET', '/departments'),
        ('GET', '/agents'),
        ('GET', '/accounts'),
        ('POST', '/accounts'),
        ('GET', '/articles'),
        ('POST', '/articles')
    ]
    
    print(f"Looking for {len(expected_endpoints)} key endpoints...")
    
    # Check if test report exists
    try:
        with open('zoho_desk_test_report.json', 'r') as f:
            report = json.load(f)
        
        # Load generated JSON file if available
        json_file_path = f"backend/generated_agents/zoho desk/zoho desk.json"
        if os.path.exists(json_file_path):
            with open(json_file_path, 'r') as f:
                operations = json.load(f)
            
            found_endpoints = set()
            for op in operations:
                method = op.get('method', '')
                endpoint = op.get('endpoint', '')
                found_endpoints.add((method, endpoint))
            
            print(f"\n✅ Found {len(operations)} total operations")
            
            # Check coverage
            covered = []
            missing = []
            for method, endpoint in expected_endpoints:
                # Check with pattern matching for parameterized endpoints
                found = False
                for fm, fe in found_endpoints:
                    if fm == method:
                        # Direct match or pattern match
                        if fe == endpoint:
                            found = True
                            break
                        # Check if it's a parameterized match
                        if '{' in endpoint:
                            base_endpoint = endpoint.split('{')[0]
                            if base_endpoint in fe:
                                found = True
                                break
                
                if found:
                    covered.append(f"{method} {endpoint}")
                else:
                    missing.append(f"{method} {endpoint}")
            
            print(f"\n📊 Endpoint Coverage:")
            print(f"  • Covered: {len(covered)}/{len(expected_endpoints)} ({len(covered)*100//len(expected_endpoints)}%)")
            print(f"  • Missing: {len(missing)}/{len(expected_endpoints)}")
            
            if missing:
                print(f"\n⚠️ Missing endpoints:")
                for endpoint in missing[:10]:  # Show first 10
                    print(f"  - {endpoint}")
            
            if covered:
                print(f"\n✅ Found endpoints:")
                for endpoint in covered[:10]:  # Show first 10
                    print(f"  - {endpoint}")
            
        else:
            print(f"⚠️ Generated JSON file not found at: {json_file_path}")
    
    except FileNotFoundError:
        print("⚠️ Test report not found. Run the test first.")
    except Exception as e:
        print(f"❌ Error checking endpoints: {e}")


if __name__ == "__main__":
    print("\n🚀 IMPROVED ZOHO DESK INTEGRATION TEST")
    print("This test verifies all improvements made to the generator")
    print()
    
    # Run the main test
    result = asyncio.run(test_zoho_desk_generation())
    
    # Check specific endpoints if generation was successful
    if result.get('success'):
        asyncio.run(check_specific_endpoints())
    
    print("\n✨ All tests completed!")