#!/usr/bin/env python3
"""
Test Claude-Powered Integration Validation
==========================================
Demonstrates how Claude validates and fixes generated integration code
"""

import asyncio
import os
from backend.services.exact_template_processor import ExactTemplateProcessor

async def test_claude_validation():
    """Test Claude validation on different APIs"""
    
    print("🧠 CLAUDE-POWERED INTEGRATION BUILDER TEST")
    print("=" * 60)
    
    # Check if Claude API key is available
    claude_key = os.getenv('CLAUDE_API_KEY') or os.getenv('ANTHROPIC_API_KEY')
    if not claude_key:
        print("⚠️  Claude API key not found. Set CLAUDE_API_KEY or ANTHROPIC_API_KEY environment variable.")
        print("   Without Claude, the system will use fallback validation.")
        print("   To test with full Claude power:")
        print("   export CLAUDE_API_KEY='your_key_here'")
        print("   export ANTHROPIC_API_KEY='your_key_here'")
        print()
    else:
        print("✅ Claude API key found - full AI validation enabled!")
    
    processor = ExactTemplateProcessor()
    
    # Test different APIs with known issues
    test_cases = [
        {
            'name': 'Razorpay',
            'description': 'Payment API with Basic Auth (should detect auth error)',
            'capabilities': [
                {'endpoint': '/orders', 'method': 'POST', 'description': 'Create order'},
                {'endpoint': '/payments/{id}/capture', 'method': 'POST', 'description': 'Capture payment'}
            ]
        },
        {
            'name': 'OpenAI', 
            'description': 'AI API with Bearer Token (should validate correctly)',
            'capabilities': [
                {'endpoint': '/chat/completions', 'method': 'POST', 'description': 'Chat completion'},
                {'endpoint': '/models', 'method': 'GET', 'description': 'List models'}
            ]
        },
        {
            'name': 'Stripe',
            'description': 'Payment API with Basic Auth (key + empty password)',
            'capabilities': [
                {'endpoint': '/charges', 'method': 'POST', 'description': 'Create charge'},
                {'endpoint': '/customers', 'method': 'POST', 'description': 'Create customer'}
            ]
        }
    ]
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. Testing {test_case['name']}")
        print(f"   {test_case['description']}")
        print("-" * 50)
        
        try:
            # Test with Claude validation
            result = await processor.process_template_with_claude_validation(
                test_case['name'],
                test_case['capabilities']
            )
            
            print(f"📊 Results for {test_case['name']}:")
            print(f"   • Operations generated: {len(result.get('operations', []))}")
            print(f"   • Claude validated: {result['config'].get('claude_validated', False)}")
            print(f"   • Validation status: {result['config'].get('validation_status', 'unknown')}")
            
            # Show Claude fixes if any
            claude_fixes = result.get('claude_fixes', [])
            if claude_fixes:
                print(f"   • Claude fixes applied: {len(claude_fixes)}")
                for fix in claude_fixes[:3]:  # Show first 3
                    print(f"     - {fix}")
                if len(claude_fixes) > 3:
                    print(f"     - ... and {len(claude_fixes) - 3} more")
            else:
                print("   • No fixes needed")
            
            # Show API requirements if discovered
            api_req = result.get('api_requirements', {})
            if api_req:
                print(f"   • Auth method: {api_req.get('auth_method', 'unknown')}")
                print(f"   • Base URL: {api_req.get('base_url', 'unknown')}")
                print(f"   • Request format: {api_req.get('request_format', 'unknown')}")
            
            # Show validation details
            validation = result.get('validation_report', {})
            if validation.get('status') == 'validated':
                print("   ✅ Integration validated successfully!")
            elif validation.get('status') == 'error':
                print(f"   ⚠️ Validation error: {validation.get('error')}")
            else:
                print("   🔧 Integration fixed by Claude")
            
        except Exception as e:
            print(f"   ❌ Test failed: {e}")
            import traceback
            traceback.print_exc()
    
    print("\n" + "=" * 60)
    print("🎯 CLAUDE VALIDATION BENEFITS:")
    print("• Detects wrong authentication methods")
    print("• Fixes f-string syntax errors automatically") 
    print("• Validates API-specific requirements")
    print("• Provides accurate parameter mapping")
    print("• Research actual API documentation")
    print("• Ensures AgentBuilder compatibility")
    print("\n✨ Your Integration Builder is now AI-powered!")

async def test_specific_validation():
    """Test specific validation features"""
    
    print("\n🔬 TESTING SPECIFIC CLAUDE FEATURES")
    print("=" * 50)
    
    from backend.services.claude_integration_validator import ClaudeIntegrationValidator
    
    validator = ClaudeIntegrationValidator()
    
    # Test authentication validation
    print("\n1. Testing Authentication Validation")
    bad_auth_code = '''
    api_token = self.config.get('api_token', '')
    headers = {
        'Authorization': f'Bearer {api_token}',  # Wrong for Razorpay!
    }
    '''
    
    auth_result = await validator.validate_authentication('Razorpay', bad_auth_code)
    print(f"   Auth validation result: {auth_result}")
    
    # Test f-string fixing
    print("\n2. Testing F-String Fixing")
    bad_fstring_code = '''
    url = f'{{base_url}}{{endpoint}}'
    error = f'Error: {{str(e)}}'
    '''
    
    fixed_code, errors = await validator.fix_fstring_syntax(bad_fstring_code)
    print(f"   Fixed {len(errors)} f-string errors")
    print(f"   Original: {bad_fstring_code[:50]}...")
    print(f"   Fixed: {fixed_code[:50]}...")
    
    # Test API research
    print("\n3. Testing API Research")
    api_info = await validator.research_api_requirements('Stripe')
    print(f"   Stripe research: {api_info}")

if __name__ == "__main__":
    print("Starting Claude Integration Validation Tests...\n")
    
    # Run main test
    asyncio.run(test_claude_validation())
    
    # Run specific feature tests
    asyncio.run(test_specific_validation())
    
    print("\nTests completed! 🎉")