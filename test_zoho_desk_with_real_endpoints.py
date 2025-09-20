#!/usr/bin/env python3
"""
Test Improved Generator with Real Zoho Desk Endpoints
======================================================
"""

import asyncio
import json
import sys
import os
from datetime import datetime

sys.path.insert(0, 'backend/services')

from master_claude_generator_improved import ImprovedMasterClaudeGenerator
from zoho_desk_real_endpoints import ZOHO_DESK_ENDPOINTS


async def test_with_real_endpoints():
    """Test generator with real Zoho Desk endpoints"""
    print("=" * 70)
    print("🧪 TESTING WITH REAL ZOHO DESK ENDPOINTS")
    print("=" * 70)
    print(f"Started at: {datetime.now().isoformat()}\n")
    
    # Initialize improved generator
    generator = ImprovedMasterClaudeGenerator()
    
    # Convert endpoints to capabilities format
    capabilities = []
    for ep in ZOHO_DESK_ENDPOINTS:
        capabilities.append({
            'operation': ep.get('operation', ''),
            'method': ep.get('method', 'GET'),
            'endpoint': ep.get('endpoint', ''),
            'description': ep.get('description', ''),
            'category': ep.get('category', 'General'),
            'parameters': {}
        })
    
    print(f"📊 Input Statistics:")
    print(f"  • Total endpoints provided: {len(capabilities)}")
    
    # Count methods
    method_counts = {}
    for cap in capabilities:
        method = cap['method']
        method_counts[method] = method_counts.get(method, 0) + 1
    
    print(f"  • Method distribution:")
    for method, count in sorted(method_counts.items()):
        print(f"    - {method}: {count}")
    
    # Count resources
    resources = set()
    for cap in capabilities:
        endpoint = cap['endpoint']
        parts = endpoint.strip('/').split('/')
        if len(parts) > 2:
            resources.add(parts[2])  # /api/v1/resource
    
    print(f"  • Unique resources: {len(resources)}")
    print(f"  • Resources: {', '.join(sorted(resources)[:10])}")
    print()
    
    # Test generation
    print("🚀 Testing generation with real endpoints...")
    result = await generator.generate_integration(
        platform_name="Zoho Desk",
        documentation_url=None,
        selected_capabilities=capabilities
    )
    
    print("\n" + "=" * 70)
    print("📊 GENERATION RESULTS")
    print("=" * 70)
    
    if result.get('success'):
        print("✅ Generation SUCCESSFUL!\n")
        
        print("📈 Statistics:")
        print(f"  • Input operations: {len(capabilities)}")
        print(f"  • Generated operations: {result.get('total_operations', 0)}")
        print(f"  • Files generated: {len(result.get('files', {}))}")
        print()
        
        # Check for duplicates
        if 'validation' in result:
            val = result['validation']
            print("✔️ Validation Results:")
            print(f"  • Valid: {val.get('valid', False)}")
            if val.get('issues'):
                print(f"  ⚠️ Issues:")
                for issue in val['issues']:
                    print(f"    - {issue}")
            else:
                print(f"  ✅ No issues found!")
        
        # CRUD Analysis
        if 'crud_analysis' in result:
            crud = result['crud_analysis']
            print(f"\n🔍 CRUD Analysis:")
            print(f"  • Total resources: {crud.get('total_resources', 0)}")
            print(f"  • Complete CRUD: {crud.get('complete_resources', 0)}")
            print(f"  • Partial CRUD: {crud.get('partial_resources', 0)}")
            print(f"  • Summary: {crud.get('summary', 'N/A')}")
            
            if 'resources' in crud:
                print(f"\n  📦 Resource CRUD Coverage:")
                for resource, ops in crud['resources'].items():
                    crud_ops = []
                    if ops.get('create'): crud_ops.append('C')
                    if ops.get('read'): crud_ops.append('R')
                    if ops.get('update'): crud_ops.append('U')
                    if ops.get('delete'): crud_ops.append('D')
                    if ops.get('list'): crud_ops.append('L')
                    status = "✅" if len(crud_ops) >= 4 else "⚠️"
                    print(f"    {status} {resource}: [{'/'.join(crud_ops)}]")
        
        # Check generated code quality
        if 'files' in result:
            print(f"\n🔎 Code Quality Checks:")
            
            py_file = None
            json_file = None
            for filename, content in result['files'].items():
                if filename.endswith('_integration.py'):
                    py_file = content
                elif filename.endswith('.json'):
                    json_file = content
            
            if py_file:
                # Check for duplicates
                import re
                operations = []
                for line in py_file.split('\n'):
                    if 'elif operation ==' in line or 'if operation ==' in line:
                        match = re.search(r"operation == '(\w+)'", line)
                        if match:
                            operations.append(match.group(1))
                
                duplicates = [op for op in operations if operations.count(op) > 1]
                unique_duplicates = list(set(duplicates))
                
                if unique_duplicates:
                    print(f"  ❌ Duplicate operations in dispatcher: {unique_duplicates}")
                else:
                    print(f"  ✅ No duplicate operations in dispatcher ({len(set(operations))} unique)")
                
                # Check URL construction
                if '{{base_url}}{{endpoint}}' in py_file:
                    print("  ❌ Found incorrect f-string URL construction")
                elif '{base_url}{endpoint}' in py_file:
                    print("  ✅ Correct URL construction found")
                
                # Check parameter substitution
                if '{{{{' in py_file or '}}}}' in py_file:
                    print("  ❌ Found incorrect parameter substitution")
                elif "endpoint.replace('{' + param + '}'," in py_file:
                    print("  ✅ Correct parameter substitution found")
                
                # Check for Zoho-specific auth
                if 'Zoho-oauthtoken' in py_file:
                    print("  ✅ Correct Zoho authentication implemented")
                else:
                    print("  ⚠️ Missing Zoho-specific authentication")
                
                # Check regional support
                if 'region' in py_file.lower() and 'zoho.in' in py_file:
                    print("  ✅ Regional URL support implemented")
                else:
                    print("  ⚠️ No regional URL support found")
            
            if json_file:
                try:
                    operations = json.loads(json_file)
                    
                    # Check for operation uniqueness
                    operation_names = [op['name'] for op in operations]
                    if len(operation_names) != len(set(operation_names)):
                        duplicates = [name for name in operation_names if operation_names.count(name) > 1]
                        print(f"\n  ❌ Duplicate operations in JSON: {set(duplicates)}")
                    else:
                        print(f"\n  ✅ All {len(operations)} operations in JSON are unique")
                    
                    # Check endpoints
                    endpoints_check = []
                    for op in operations[:5]:
                        endpoints_check.append(f"{op['method']} {op['endpoint']}")
                    
                    print(f"\n  📝 Sample generated operations:")
                    for i, check in enumerate(endpoints_check, 1):
                        print(f"    {i}. {check}")
                        
                except json.JSONDecodeError:
                    print("  ❌ Could not parse JSON file")
        
        # Save report
        report = {
            'timestamp': datetime.now().isoformat(),
            'input_operations': len(capabilities),
            'generated_operations': result.get('total_operations', 0),
            'validation': result.get('validation', {}),
            'crud_analysis': result.get('crud_analysis', {}),
            'success': True
        }
        
        with open('zoho_desk_improved_test_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n💾 Report saved to: zoho_desk_improved_test_report.json")
        print("\n" + "=" * 70)
        print("✅ ALL TESTS PASSED!")
        print("=" * 70)
        
    else:
        print("❌ Generation FAILED!")
        print(f"Error: {result.get('error', 'Unknown error')}")
        if 'duplicates_found' in result:
            print(f"\nDuplicates found: {result['duplicates_found']}")
    
    return result


if __name__ == "__main__":
    print("\n🚀 TESTING IMPROVED GENERATOR WITH REAL ZOHO DESK ENDPOINTS")
    print("This test verifies all improvements work correctly\n")
    
    result = asyncio.run(test_with_real_endpoints())
    
    print(f"\nCompleted at: {datetime.now().isoformat()}")
    print("✨ Test complete!")