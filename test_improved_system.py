#!/usr/bin/env python3
"""
Test Improved System
====================
Test the complete improved system with auto-validation and comprehensive endpoint discovery.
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

async def test_improved_system():
    """Test the complete improved system"""
    
    print("🚀 TESTING IMPROVED INTEGRATION BUILDER SYSTEM")
    print("=" * 70)
    
    try:
        from master_claude_generator import MasterClaudeGenerator
        from integration_auto_validator import IntegrationAutoValidator
        from platform_auth_detector import PlatformAuthDetector
        from improved_claude_extractor import ImprovedClaudeExtractor
        
        # Initialize components
        generator = MasterClaudeGenerator()
        validator = IntegrationAutoValidator()
        auth_detector = PlatformAuthDetector()
        extractor = ImprovedClaudeExtractor()
        
        print("✅ All components initialized successfully")
        
        # Test platforms with different requirements
        test_platforms = [
            {
                'name': 'Slack',
                'expected_endpoints': 50,  # Should find 50+ endpoints, not just 1
                'auth_type': 'bearer'
            },
            {
                'name': 'Razorpay', 
                'expected_endpoints': 20,
                'auth_type': 'basic'
            },
            {
                'name': 'Notion',
                'expected_endpoints': 15,
                'auth_type': 'bearer'
            }
        ]
        
        results = {}
        
        for platform in test_platforms:
            platform_name = platform['name']
            print(f"\n🎯 Testing {platform_name} Integration")
            print("=" * 50)
            
            # Test 1: Endpoint Discovery
            print(f"1️⃣ Testing endpoint discovery...")
            try:
                discovery_result = extractor.extract_comprehensive_endpoints(platform_name)
                endpoints_found = len(discovery_result.get('endpoints', []))
                print(f"   📊 Found {endpoints_found} endpoints (expected: {platform['expected_endpoints']}+)")
                
                discovery_success = endpoints_found >= platform['expected_endpoints'] * 0.8  # Allow 80% threshold
            except Exception as e:
                print(f"   ❌ Discovery failed: {e}")
                discovery_success = False
                endpoints_found = 0
            
            # Test 2: Authentication Detection
            print(f"2️⃣ Testing authentication detection...")
            try:
                auth_pattern = auth_detector.detect_authentication(platform_name)
                auth_code = auth_detector.generate_auth_code(platform_name)
                print(f"   🔐 Detected: {auth_pattern.get('type')} (expected: {platform['auth_type']})")
                
                auth_success = auth_pattern.get('type') == platform['auth_type']
                auth_code_length = len(auth_code)
            except Exception as e:
                print(f"   ❌ Auth detection failed: {e}")
                auth_success = False
                auth_code_length = 0
            
            # Test 3: Integration Generation with Auto-Validation
            print(f"3️⃣ Testing integration generation...")
            try:
                generation_result = await generator.generate_integration(platform_name)
                
                generation_success = generation_result.get('success', False)
                total_operations = generation_result.get('total_operations', 0)
                validation_cycles = generation_result.get('validation', {}).get('validation_cycles', 0)
                issues_resolved = generation_result.get('validation', {}).get('issues_resolved', 0)
                
                print(f"   🏗️  Generated: {total_operations} operations")
                print(f"   🔍 Validation cycles: {validation_cycles}")
                print(f"   🔧 Issues resolved: {issues_resolved}")
                
            except Exception as e:
                print(f"   ❌ Generation failed: {e}")
                generation_success = False
                total_operations = 0
                validation_cycles = 0
                issues_resolved = 0
            
            # Test 4: Code Quality Validation
            print(f"4️⃣ Testing generated code quality...")
            try:
                if generation_result.get('files', {}).get(f'{platform_name.lower()}_integration.py'):
                    generated_code = generation_result['files'][f'{platform_name.lower()}_integration.py']
                    
                    # Run direct validation
                    validation_result = validator.validate_and_fix_integration(
                        platform_name, generated_code, max_cycles=1
                    )
                    
                    code_quality_success = validation_result['success']
                    remaining_issues = len(validation_result['final_validation']['issues'])
                    
                    print(f"   📋 Code quality: {'✅ PASS' if code_quality_success else '❌ FAIL'}")
                    print(f"   🐛 Remaining issues: {remaining_issues}")
                else:
                    code_quality_success = False
                    remaining_issues = -1
                    print(f"   ❌ No generated code to validate")
                    
            except Exception as e:
                print(f"   ❌ Code quality test failed: {e}")
                code_quality_success = False
                remaining_issues = -1
            
            # Calculate overall score
            tests_passed = sum([
                discovery_success,
                auth_success, 
                generation_success,
                code_quality_success
            ])
            overall_score = (tests_passed / 4) * 100
            
            results[platform_name] = {
                'overall_score': overall_score,
                'tests_passed': f"{tests_passed}/4",
                'discovery': {
                    'success': discovery_success,
                    'endpoints_found': endpoints_found,
                    'expected': platform['expected_endpoints']
                },
                'authentication': {
                    'success': auth_success,
                    'detected_type': auth_pattern.get('type') if 'auth_pattern' in locals() else 'unknown',
                    'expected_type': platform['auth_type']
                },
                'generation': {
                    'success': generation_success,
                    'operations': total_operations,
                    'validation_cycles': validation_cycles,
                    'issues_resolved': issues_resolved
                },
                'code_quality': {
                    'success': code_quality_success,
                    'remaining_issues': remaining_issues
                }
            }
            
            # Print platform summary
            status_emoji = "✅" if overall_score >= 75 else "⚠️" if overall_score >= 50 else "❌"
            print(f"\n   {status_emoji} {platform_name} Overall Score: {overall_score:.1f}% ({tests_passed}/4 tests passed)")
        
        # Print final summary
        print(f"\n🎯 SYSTEM TEST SUMMARY")
        print("=" * 50)
        
        for platform_name, result in results.items():
            score = result['overall_score']
            status_emoji = "✅" if score >= 75 else "⚠️" if score >= 50 else "❌"
            print(f"{status_emoji} {platform_name}: {score:.1f}% ({result['tests_passed']})")
            
            # Show key metrics
            print(f"   📊 Endpoints: {result['discovery']['endpoints_found']}/{result['discovery']['expected']}")
            print(f"   🔐 Auth: {result['authentication']['detected_type']} ({'✅' if result['authentication']['success'] else '❌'})")
            print(f"   🏗️  Operations: {result['generation']['operations']}")
            print(f"   🐛 Issues: {result['code_quality']['remaining_issues']}")
        
        # Calculate system health
        avg_score = sum(r['overall_score'] for r in results.values()) / len(results)
        passing_platforms = len([r for r in results.values() if r['overall_score'] >= 75])
        
        print(f"\n🌟 SYSTEM HEALTH:")
        print(f"   Average Score: {avg_score:.1f}%")
        print(f"   Passing Platforms: {passing_platforms}/{len(results)}")
        
        if avg_score >= 75:
            print(f"   🎉 SYSTEM STATUS: EXCELLENT - Ready for production!")
        elif avg_score >= 50:
            print(f"   ⚠️ SYSTEM STATUS: GOOD - Minor improvements needed")
        else:
            print(f"   ❌ SYSTEM STATUS: NEEDS WORK - Significant improvements required")
        
        return results
        
    except Exception as e:
        print(f"❌ System test failed: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    result = asyncio.run(test_improved_system())
    
    if result:
        print(f"\n✅ System test completed!")
        
        # Save results to file
        with open('system_test_results.json', 'w') as f:
            json.dump(result, f, indent=2)
        print(f"📄 Results saved to system_test_results.json")
    else:
        print(f"\n❌ System test failed")