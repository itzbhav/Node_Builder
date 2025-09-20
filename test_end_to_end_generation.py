#!/usr/bin/env python3
"""
Test End-to-End Generation
==========================
Test complete integration generation with all improvements and auto-validation.
"""

import asyncio
import json
import sys
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv('backend/.env')

# Add backend/services to path
sys.path.insert(0, 'backend/services')

async def test_complete_generation():
    """Test complete integration generation with auto-validation"""
    
    print("🚀 TESTING COMPLETE INTEGRATION GENERATION")
    print("=" * 60)
    
    try:
        # Test with a simple platform first
        platform_name = "Test Platform"
        
        print(f"1️⃣ Testing {platform_name} generation...")
        
        # Create mock capabilities that should work
        mock_capabilities = [
            {
                'operation': 'create_order',
                'method': 'POST',
                'endpoint': '/v1/orders',
                'description': 'Create a new order',
                'category': 'orders'
            },
            {
                'operation': 'get_order',
                'method': 'GET', 
                'endpoint': '/v1/orders/{id}',
                'description': 'Get order details',
                'category': 'orders'
            },
            {
                'operation': 'list_orders',
                'method': 'GET',
                'endpoint': '/v1/orders',
                'description': 'List all orders',
                'category': 'orders'
            }
        ]
        
        # Import the master generator
        from master_claude_generator import MasterClaudeGenerator
        
        generator = MasterClaudeGenerator()
        
        # Generate integration
        print(f"2️⃣ Generating integration...")
        generation_result = generator._generate_with_validation_and_json(
            platform_name, mock_capabilities
        )
        
        if generation_result.get('success'):
            print(f"✅ Generation successful!")
            print(f"   📊 Operations: {generation_result.get('total_operations')}")
            print(f"   📁 Files: {len(generation_result.get('files', {}))}")
            
            # Check auto-validation results
            validation = generation_result.get('validation', {})
            if 'validation_cycles' in validation:
                cycles = validation['validation_cycles']
                resolved = validation.get('issues_resolved', 0)
                print(f"   🔍 Auto-validation: {cycles} cycles, {resolved} issues resolved")
            
            # Show generated files
            files = generation_result.get('files', {})
            print(f"   📄 Generated files:")
            for filename, content in files.items():
                print(f"      - {filename} ({len(content)} chars)")
            
            # Check the Python code quality
            py_file = f'{platform_name.lower().replace(" ", "_")}_integration.py'
            if py_file in files:
                py_code = files[py_file]
                
                print(f"3️⃣ Analyzing generated code quality...")
                
                # Check for key improvements
                checks = {
                    'params_extraction': 'params = query_data.get(\'parameters\', {})' in py_code,
                    'correct_signatures': '_execute_operation(self, session, headers, operation, query_data, params)' in py_code,
                    'no_duplicate_functions': py_code.count('async def _create_order(') <= 1,
                    'proper_imports': 'from typing import Dict, Any, List, Optional' in py_code,
                    'base_node_import': 'from ..base import BaseNode' in py_code
                }
                
                passed_checks = sum(checks.values())
                total_checks = len(checks)
                
                print(f"   📋 Code quality checks: {passed_checks}/{total_checks}")
                for check_name, passed in checks.items():
                    status = "✅" if passed else "❌"
                    print(f"      {status} {check_name.replace('_', ' ').title()}")
                
                quality_score = (passed_checks / total_checks) * 100
                
                if quality_score >= 80:
                    print(f"   🎉 Code Quality: EXCELLENT ({quality_score:.1f}%)")
                elif quality_score >= 60:
                    print(f"   ⚠️ Code Quality: GOOD ({quality_score:.1f}%)")
                else:
                    print(f"   ❌ Code Quality: NEEDS WORK ({quality_score:.1f}%)")
                
                # Save the generated code for inspection
                output_file = f'generated_{platform_name.lower().replace(" ", "_")}_integration.py'
                with open(output_file, 'w') as f:
                    f.write(py_code)
                print(f"   💾 Saved generated code to {output_file}")
                
                return {
                    'success': True,
                    'platform': platform_name,
                    'endpoints_count': generation_result.get('total_operations'),
                    'files_count': len(files),
                    'quality_score': quality_score,
                    'checks_passed': f"{passed_checks}/{total_checks}",
                    'auto_validation_cycles': validation.get('validation_cycles', 0),
                    'issues_resolved': validation.get('issues_resolved', 0)
                }
            else:
                print(f"❌ No Python integration file generated")
                return {'success': False, 'error': 'No Python file generated'}
        else:
            print(f"❌ Generation failed: {generation_result.get('error')}")
            return {'success': False, 'error': generation_result.get('error')}
            
    except Exception as e:
        print(f"❌ Complete generation test failed: {e}")
        import traceback
        traceback.print_exc()
        return {'success': False, 'error': str(e)}

if __name__ == "__main__":
    result = asyncio.run(test_complete_generation())
    
    if result and result.get('success'):
        print(f"\n🎯 END-TO-END GENERATION TEST: SUCCESS!")
        print(f"   Quality Score: {result['quality_score']:.1f}%")
        print(f"   Checks Passed: {result['checks_passed']}")
        print(f"   Auto-validation: {result['auto_validation_cycles']} cycles")
        print(f"   Issues Resolved: {result['issues_resolved']}")
    else:
        print(f"\n❌ END-TO-END GENERATION TEST: FAILED")
        if result:
            print(f"   Error: {result.get('error')}")