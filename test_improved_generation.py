#!/usr/bin/env python3
"""
Test the improved code generation for Slack integration
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.services.template_code_generator import TemplateCodeGenerator

def test_improved_generation():
    """Test the improved template generation with proper Slack endpoints"""
    
    # Create generator
    generator = TemplateCodeGenerator()
    
    # Test data with proper Slack endpoints
    test_capabilities = [
        {
            'name': 'conversations_list',
            'endpoint': '/api/conversations.list',
            'method': 'POST',
            'description': 'List all conversations in the workspace'
        },
        {
            'name': 'chat_postMessage',
            'endpoint': '/api/chat.postMessage',
            'method': 'POST',
            'description': 'Send a message to a channel'
        },
        {
            'name': 'users_info',
            'endpoint': '/api/users.info',
            'method': 'POST',
            'description': 'Get information about a user'
        },
        {
            'name': 'conversations_create',
            'endpoint': '/api/conversations.create',
            'method': 'POST',
            'description': 'Create a new conversation'
        },
        {
            'name': 'files_upload',
            'endpoint': '/api/files.upload',
            'method': 'POST',
            'description': 'Upload a file to Slack'
        }
    ]
    
    platform_data = {
        'platform': 'Slack',
        'platform_name': 'Slack',
        'capabilities': test_capabilities,
        'total_capabilities': len(test_capabilities),
        'auth_type': 'Bearer Token',
        'api_version': 'v2',
        'base_url': 'https://slack.com/api'
    }
    
    # Generate the integration code
    print("🚀 Generating improved Slack integration...")
    code = generator.generate_integration_node(platform_data)
    
    # Check for improvements
    improvements = []
    
    # Check 1: No more '/api/unknown' URLs
    if '/api/unknown' not in code:
        improvements.append("✅ No '/api/unknown' URLs found")
    else:
        improvements.append("❌ Still contains '/api/unknown' URLs")
    
    # Check 2: Proper method names (conversations_list instead of capability_...)
    if 'conversations_list' in code:
        improvements.append("✅ Proper method names (conversations_list)")
    else:
        improvements.append("❌ Method names not improved")
    
    # Check 3: Correct URL construction for Slack
    if 'https://slack.com/api/conversations.list' in code or '{base_url}/conversations.list' in code:
        improvements.append("✅ Correct URL construction for Slack APIs")
    else:
        improvements.append("❌ URL construction still incorrect")
    
    # Check 4: Proper operation enum values
    if '"conversations_list"' in code:
        improvements.append("✅ Clean operation enum values")
    else:
        improvements.append("❌ Operation enum values not cleaned")
    
    # Check 5: No convoluted operation IDs
    if 'capability_post__api_' not in code:
        improvements.append("✅ No convoluted operation IDs")
    else:
        improvements.append("❌ Still contains convoluted operation IDs")
    
    # Print results
    print("\n📊 Improvement Check Results:")
    for improvement in improvements:
        print(f"  {improvement}")
    
    # Save the generated code for inspection
    output_file = 'test_generated_slack_integration.py'
    with open(output_file, 'w') as f:
        f.write(code)
    print(f"\n💾 Generated code saved to: {output_file}")
    
    # Show a sample of the generated code
    print("\n📝 Sample of generated code:")
    print("=" * 60)
    lines = code.split('\n')
    # Show the operations enum
    for i, line in enumerate(lines):
        if '"enum":' in line:
            print('\n'.join(lines[i:min(i+10, len(lines))]))
            break
    
    print("\n" + "=" * 60)
    # Show a sample method
    for i, line in enumerate(lines):
        if 'async def _conversations_list' in line:
            print('\n'.join(lines[i:min(i+15, len(lines))]))
            break
    
    return all('✅' in imp for imp in improvements)

if __name__ == "__main__":
    success = test_improved_generation()
    if success:
        print("\n🎉 All improvements successfully implemented!")
    else:
        print("\n⚠️ Some improvements still needed")
    sys.exit(0 if success else 1)