#!/usr/bin/env python3
"""
Fix Existing Integrations
=========================
Automatically validate and fix all existing generated integrations
to ensure they follow the Razorpay working pattern.
"""

import os
import sys
import asyncio
from pathlib import Path

# Add backend/services to path
sys.path.insert(0, 'backend/services')

async def fix_all_integrations():
    """Fix all existing integrations using auto-validator"""
    
    print("🔧 FIXING ALL EXISTING INTEGRATIONS")
    print("=" * 50)
    
    try:
        from integration_auto_validator import IntegrationAutoValidator
        from platform_auth_detector import PlatformAuthDetector
        
        validator = IntegrationAutoValidator()
        auth_detector = PlatformAuthDetector()
        
        # Find all integration directories
        agents_dir = Path("backend/generated_agents")
        
        if not agents_dir.exists():
            print("❌ No generated_agents directory found")
            return
        
        integration_dirs = [d for d in agents_dir.iterdir() if d.is_dir()]
        print(f"📁 Found {len(integration_dirs)} integration directories")
        
        results = {}
        
        for integration_dir in integration_dirs:
            platform_name = integration_dir.name
            print(f"\n🔍 Processing {platform_name}...")
            
            # Find Python integration file
            py_files = list(integration_dir.glob("*_integration.py"))
            if not py_files:
                py_files = list(integration_dir.glob("*.py"))
                py_files = [f for f in py_files if 'integration' in f.name.lower() or 'node' in f.name.lower()]
            
            if not py_files:
                print(f"   ⚠️ No integration Python file found in {platform_name}")
                continue
            
            py_file = py_files[0]
            print(f"   📄 Found integration file: {py_file.name}")
            
            # Read current code
            try:
                with open(py_file, 'r') as f:
                    current_code = f.read()
            except Exception as e:
                print(f"   ❌ Failed to read {py_file}: {e}")
                continue
            
            # Validate and fix the integration
            print(f"   🔧 Running auto-validation and fixing...")
            
            validation_result = validator.validate_and_fix_integration(
                platform_name, current_code, max_cycles=3
            )
            
            # Save the fixed code
            if validation_result['success'] and validation_result['final_code'] != current_code:
                try:
                    # Backup original
                    backup_file = py_file.with_suffix('.py.backup')
                    with open(backup_file, 'w') as f:
                        f.write(current_code)
                    print(f"   💾 Backed up original to {backup_file.name}")
                    
                    # Save fixed code
                    with open(py_file, 'w') as f:
                        f.write(validation_result['final_code'])
                    print(f"   ✅ Fixed and saved {py_file.name}")
                    
                    results[platform_name] = {
                        'status': 'fixed',
                        'cycles': validation_result['cycles_completed'],
                        'issues_resolved': validation_result['issues_resolved'],
                        'final_validation': validation_result['final_validation']
                    }
                    
                except Exception as e:
                    print(f"   ❌ Failed to save fixed code: {e}")
                    results[platform_name] = {
                        'status': 'fix_failed',
                        'error': str(e)
                    }
            
            elif validation_result['success']:
                print(f"   ✅ Code already valid, no changes needed")
                results[platform_name] = {
                    'status': 'already_valid',
                    'validation': validation_result['final_validation']
                }
            else:
                print(f"   ❌ Validation failed after {validation_result['cycles_completed']} cycles")
                results[platform_name] = {
                    'status': 'validation_failed',
                    'issues': len(validation_result['final_validation']['issues']),
                    'final_validation': validation_result['final_validation']
                }
        
        # Print summary
        print(f"\n📊 FIXING RESULTS SUMMARY")
        print("=" * 50)
        
        fixed_count = len([r for r in results.values() if r['status'] == 'fixed'])
        valid_count = len([r for r in results.values() if r['status'] == 'already_valid'])
        failed_count = len([r for r in results.values() if r['status'] in ['fix_failed', 'validation_failed']])
        
        print(f"✅ Fixed: {fixed_count}")
        print(f"✅ Already Valid: {valid_count}")
        print(f"❌ Failed: {failed_count}")
        print(f"📊 Total: {len(results)}")
        
        # Show details for each platform
        for platform, result in results.items():
            status_emoji = {
                'fixed': '🔧',
                'already_valid': '✅',
                'fix_failed': '❌',
                'validation_failed': '⚠️'
            }
            emoji = status_emoji.get(result['status'], '❓')
            print(f"   {emoji} {platform}: {result['status']}")
            
            if result['status'] == 'fixed':
                print(f"      Cycles: {result['cycles']}, Issues resolved: {result['issues_resolved']}")
            elif result['status'] == 'validation_failed':
                print(f"      Issues remaining: {result['issues']}")
        
        return results
        
    except Exception as e:
        print(f"❌ Error fixing integrations: {e}")
        import traceback
        traceback.print_exc()
        return {}


if __name__ == "__main__":
    result = asyncio.run(fix_all_integrations())
    
    if result:
        print(f"\n🎯 Integration fixing completed!")
        
        # Check if any need attention
        needs_attention = [p for p, r in result.items() if r['status'] in ['fix_failed', 'validation_failed']]
        if needs_attention:
            print(f"⚠️ Platforms needing attention: {', '.join(needs_attention)}")
        else:
            print(f"✅ All integrations are now working properly!")
    else:
        print(f"\n❌ Integration fixing failed")